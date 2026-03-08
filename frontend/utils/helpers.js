
export const DISASTER_COLORS = {
  "Fire Disaster": { bg: "#ff4444", glow: "#ff6666", accent: "#ff2222", icon: "🔥" },
  "Water Disaster": { bg: "#2277ff", glow: "#44aaff", accent: "#0055ff", icon: "🌊" },
  "Infrastructure Damage": { bg: "#ff8800", glow: "#ffaa33", accent: "#ff6600", icon: "🏗️" },
  "Land Disaster": { bg: "#22cc66", glow: "#44ee88", accent: "#00aa44", icon: "⛰️" },
  "Non-Disaster": { bg: "#888888", glow: "#aaaaaa", accent: "#666666", icon: "✅" },
  "Unknown": { bg: "#9944ff", glow: "#bb66ff", accent: "#7722dd", icon: "❓" }
};

export const getDisasterColor = (type) =>
  DISASTER_COLORS[type] || DISASTER_COLORS["Unknown"];

export const formatTime = (ts) => {
  const d = new Date(ts);
  return d.toLocaleTimeString("en-US",{hour:"2-digit",minute:"2-digit",second:"2-digit"});
};
