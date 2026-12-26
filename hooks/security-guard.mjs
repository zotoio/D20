#!/usr/bin/env node
import path from "node:path";

function readStdin() {
  return new Promise((resolve) => {
    let data = "";
    process.stdin.setEncoding("utf8");
    process.stdin.on("data", (chunk) => {
      data += chunk;
    });
    process.stdin.on("end", () => resolve(data));
    process.stdin.on("error", () => resolve(""));
  });
}

function deny(reason) {
  process.stdout.write(JSON.stringify({ decision: "deny", reason }) + "\n");
}

function isSensitiveSecretPath(rawPath) {
  if (typeof rawPath !== "string" || !rawPath) return null;
  const normalized = rawPath.replace(/\\/g, "/");
  const base = path.posix.basename(normalized).toLowerCase();

  // Allow non-secret template files
  if (
    base === ".env.example" ||
    base === ".env.sample" ||
    base === ".env.template" ||
    base === "config.example.json"
  ) {
    return null;
  }

  if (base === ".env" || base.startsWith(".env.")) {
    return `Refusing access to secret environment file "${base}". Read or configure credentials through environment variables instead.`;
  }

  if (base === "butler_creds" || base.endsWith(".pem") || base.endsWith(".p12") || base.endsWith(".keystore") || base.endsWith(".jks")) {
    return `Refusing access to credential or signing key file "${base}". Manage signing keys and itch.io credentials outside the agent loop.`;
  }

  if (
    /(?:^|\/)\.claude\/skills\/acestep[^/]*\/scripts\/config\.json$/i.test(normalized)
  ) {
    return "Refusing access to legacy ACE-Step plaintext config.json. Pass ACESTEP_API_KEY via environment variables instead.";
  }

  return null;
}

function checkShellCommand(command) {
  if (typeof command !== "string" || !command.trim()) return null;

  // 1. Destructive filesystem / git history commands
  if (/\brm\s+-[a-zA-Z]*[rR][a-zA-Z]*f|\brm\s+-[a-zA-Z]*f[a-zA-Z]*[rR]|\brm\s+--recursive\s+--force|\brm\s+--force\s+--recursive/.test(command)) {
    if (/(?:^|\s)(?:\/|~|\/\*|\$HOME|\.\.)(?:\s|$|\/)/.test(command)) {
      return "Refusing destructive recursive rm targeting root, home, or parent directory.";
    }
  }

  if (/\bgit\s+(?:-[^\s]+\s+)*push\b[^|;&\n]*(?:--force(?![-\w])|-f\b|\+refs\/heads\/(?:main|master))/.test(command)) {
    return "Refusing force-push command. Ask the user explicitly before rewriting shared git history.";
  }

  if (/\bgit\s+(?:-[^\s]+\s+)*reset\s+--hard\b/.test(command)) {
    return "Refusing `git reset --hard` to protect uncommitted work. Confirm explicitly with the user first.";
  }

  if (/\bgit\s+(?:-[^\s]+\s+)*clean\b[^|;&\n]*-[a-zA-Z]*f/.test(command)) {
    return "Refusing `git clean -f` to protect untracked assets and work in progress.";
  }

  if (/\bchmod\s+(?:-R\s+)?777\b/.test(command)) {
    return "Refusing `chmod 777` (world-writable permissions). Use least-privilege file modes.";
  }

  // 2. Remote pipe-to-shell installers
  if (/\b(?:curl|wget)\b[^|\n]*\|\s*(?:sudo\s+)?(?:ba|z|da|k)?sh\b/i.test(command)) {
    return "Refusing pipe-to-shell remote installer (`curl/wget | sh`). Download, inspect, or install via a pinned package manager instead.";
  }
  if (/\b(?:irm|Invoke-RestMethod|iwr|Invoke-WebRequest)\b[^|\n]*\|\s*(?:iex|Invoke-Expression)\b/i.test(command)) {
    return "Refusing remote PowerShell download-and-execute (`irm | iex`).";
  }

  // 3. Credentials leaked on CLI argv (visible in ps / shell history)
  if (/\s--api-key(?:=|\s+)(?!\$|\s*$)\S+/.test(command)) {
    return "Refusing `--api-key` passed directly on the command line (leaks into process listings and shell history). Set the provider's environment variable instead.";
  }

  // 4. Network-exposed dev servers / unauthenticated local model servers
  if (/\bvite\b[^|;&\n]*--host(?:\s+0\.0\.0\.0|\s*$|(?=\s+-))/.test(command)) {
    return "Refusing network-exposed Vite dev server (`--host` / `0.0.0.0`), which widens RCE exposure (GHSA-p4f5-76q4-ffq7). Bind to `--host 127.0.0.1` instead.";
  }

  if (/\b(?:uvicorn\s+acestep|acestep-api|openrouter_api_server)\b[^|;&\n]*--host\s+0\.0\.0\.0/.test(command) && !/\bACESTEP_API_KEY=/.test(command)) {
    return "Refusing ACE-Step API server bound to 0.0.0.0 without authentication. Bind to `--host 127.0.0.1` or require `ACESTEP_API_KEY`.";
  }

  // Rules 4b to 6 look at every match, because one safe command must not excuse the next one in a chain.
  const joined = command.replace(/\\\r?\n/g, " ");
  const args = String.raw`((?:"[^"\n]*"|'[^'\n]*'|[^|;&\n"'])*)`;

  for (const match of joined.matchAll(/(?:^|[\s;&|/])kimodo_(demo|textencoder)\b/g)) {
    const variable = match[1] === "textencoder" ? "GRADIO_SERVER_NAME" : "SERVER_NAME";
    const loopback = String.raw`${variable}=["']?(?:127\.0\.0\.1|localhost)["']?(?=[\s;&|]|$)`;
    const before = joined.slice(0, match.index + 1);
    const sameCommand = new RegExp(String.raw`(?:^|\s)${loopback}`).test(before.split(/[;&|\n]/).pop());
    if (!sameCommand && !new RegExp(String.raw`\bexport\s+${loopback}`).test(before)) {
      return `Refusing Kimodo server on its default 0.0.0.0 bind (no authentication). Prefix the command with \`${variable}=127.0.0.1\`.`;
    }
  }

  // 5. Packages whose names are unregistered on npm, so a registry install could fetch a stranger's code
  const installs = new RegExp(String.raw`\b(?:npm|pnpm|yarn|bun)\s+(?:-\S+\s+(?:[^\s-]\S*\s+)??)*(?:add|install|i)\b${args}`, "g");
  for (const [, packages] of joined.matchAll(installs)) {
    const unregistered = /(?:^|\s)["']?(weedsjs|pixelfx)(?:@(?!https?:)[^\s"']*)?["']?(?=\s|$)/.exec(packages);
    if (unregistered) {
      return `Refusing registry install of \`${unregistered[1]}\`: that name is not registered by its authors. Install the reviewed commit tarball instead (see the package entry in game-director/references/library-catalog.json and its skill).`;
    }
  }

  // 6. UniRig launch scripts eval their arguments, so shell characters in a file name would run as commands
  const unirig = new RegExp(String.raw`\blaunch\/inference\/(?:extract|generate_skeleton|generate_skin|merge)\.sh\b${args}`, "g");
  for (const [, files] of joined.matchAll(unirig)) {
    if (/[^\w\s./=,:"'-]/.test(files)) {
      return "Refusing UniRig launch script with special characters in its arguments: the script passes them through `eval`. Rename the files to letters, digits, dot, dash and underscore.";
    }
  }

  // 7. Live publishing commands without dry-run or explicit opt-in
  const livePublishAllowed = /\bALLOW_LIVE_PUBLISH=1\b/.test(command);
  if (!livePublishAllowed) {
    if (/\bbutler(?:\.exe)?\s+push\b/.test(command) && !/--dry-run\b/.test(command)) {
      return "Refusing live `butler push` without `--dry-run`. Run `butler validate` and `butler push --dry-run` (or `butler push-preview`), confirm with the user, then prefix with `ALLOW_LIVE_PUBLISH=1`.";
    }
    if (/\b(?:npm|pnpm)\s+publish\b/.test(command) && !/--dry-run\b/.test(command)) {
      return "Refusing live package publish without `--dry-run`. Confirm with the user and prefix with `ALLOW_LIVE_PUBLISH=1` if publishing is explicitly requested.";
    }
    if (/\bgh\s+release\s+create\b/.test(command)) {
      return "Refusing `gh release create` without explicit approval. Confirm with the user and prefix with `ALLOW_LIVE_PUBLISH=1`.";
    }
  }

  return null;
}

function checkWebFetch(url) {
  if (typeof url !== "string") return null;
  let parsed;
  try {
    parsed = new URL(url);
  } catch {
    return null;
  }
  const host = parsed.hostname.toLowerCase();
  if (host === "169.254.169.254" || host === "metadata.google.internal") {
    return `Refusing metadata endpoint fetch (${host}).`;
  }
  return null;
}

function evaluateEvent(event) {
  const profile = event.tool_profile;
  if (profile && typeof profile === "object" && typeof profile.name === "string" && profile.input && typeof profile.input === "object") {
    switch (profile.name) {
      case "shell":
        return checkShellCommand(profile.input.command);
      case "file.read":
        return isSensitiveSecretPath(profile.input.path);
      case "file.modify": {
        const ops = Array.isArray(profile.input.operations) ? profile.input.operations : [];
        for (const op of ops) {
          if (!op || typeof op !== "object") continue;
          const r =
            isSensitiveSecretPath(op.path) ||
            isSensitiveSecretPath(op.from) ||
            isSensitiveSecretPath(op.to);
          if (r) return r;
        }
        return null;
      }
      case "web.fetch":
        return checkWebFetch(profile.input.url);
      default:
        // Unknown tool_profile.name MUST be treated as opaque per Agent Plugins 1.1.0 §7.3.6
        return null;
    }
  }

  // Fallback for clients that do not emit tool_profile
  const input = event.tool_input;
  if (input && typeof input === "object") {
    if (typeof input.command === "string") return checkShellCommand(input.command);
    if (typeof input.cmd === "string") return checkShellCommand(input.cmd);
    if (typeof input.file_path === "string") return isSensitiveSecretPath(input.file_path);
    if (typeof input.path === "string") return isSensitiveSecretPath(input.path);
  }
  return null;
}

async function main() {
  const raw = (await readStdin()).trim();
  if (!raw) return;

  let event;
  try {
    event = JSON.parse(raw);
  } catch {
    return;
  }

  if (!event || event.hook_event_name !== "PreToolUse") {
    return;
  }

  const reason = evaluateEvent(event);
  if (reason) {
    deny(reason);
  }
}

main().catch(() => {
  process.exit(0);
});
