/** Mirrors `@demos/quality` in zotoio/D20-games (`packages/quality`). Keep these ids and labels identical. */
export const QUALITY_PRESETS = ["mobile", "low", "medium", "high", "ultra"] as const;
export type QualityPresetId = (typeof QUALITY_PRESETS)[number];

export const QUALITY_OVERRIDES = ["auto", ...QUALITY_PRESETS] as const;
export type QualityOverride = (typeof QUALITY_OVERRIDES)[number];

export const QUALITY_OVERRIDE_LABELS: Readonly<Record<QualityOverride, string>> = {
  auto: "Auto",
  mobile: "Mobile",
  low: "Low",
  medium: "Medium",
  high: "High",
  ultra: "Ultra",
};

/** First-person hands and held objects stay at LOD0 on every preset. */
export const VIEWMODEL_LOD = 0;

export type GpuTier = "software" | "mobile" | "integrated" | "discrete" | "unknown";

export interface DeviceSignals {
  coarsePointer: boolean;
  anyCoarsePointer?: boolean;
  maxTouchPoints: number;
  hasTouchStart: boolean;
  userAgentDataMobile?: boolean;
  userAgent?: string;
  viewportWidth: number;
  viewportHeight: number;
  devicePixelRatio: number;
  deviceMemoryGb?: number;
  hardwareConcurrency?: number;
  gpuRenderer?: string;
  gpuAdapter?: string;
  gpuTier?: GpuTier;
  screenPixelCount?: number;
  saveData?: boolean;
  batteryCharging?: boolean;
  batteryLevel?: number;
  powerSaving?: boolean;
}

export interface DeviceProfile {
  isSoftwareRenderer: boolean;
  isMobileGpu: boolean;
  isMobileViewport: boolean;
  isTouchPrimary: boolean;
  isMobile: boolean;
  isLowPower: boolean;
  gpuTier: GpuTier;
  recommendedPreset: QualityPresetId;
}

export interface QualityBudget {
  id: QualityPresetId;
  maxPixelRatio: number;
  minPixelRatio: number;
  anisotropyCap: number;
  farScale: number;
  fogDensityScale: number;
  /** Multiplier < 1 switches LODs (e.g. -lod1 / -lod2) earlier. Viewmodels ignore this and stay at LOD0. */
  lodBias: number;
  foliageDensity: number;
  shadowMapSize: number;
  shadowDistanceScale: number;
  shadowCascades: number;
  particleScale: number;
  crowdScale: number;
  fireScale: number;
  lightBudgetScale: number;
  postEnabled: boolean;
  bloomEnabled: boolean;
  samples: number;
  targetFps: number;
  floorFps: number;
}

export interface SettledQuality {
  preset: QualityPresetId;
  pixelRatio: number;
  trim: number;
}
