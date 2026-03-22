/**
 * YouTube URL utility functions
 */

export const extractYouTubeVideoId = (url) => {
  if (!url) return null;
  
  // Handle different YouTube URL formats
  const patterns = [
    // Standard YouTube URLs
    /(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)/,
    // Short YouTube URLs
    /youtu\.be\/([^&\n?#]+)/,
    // YouTube embed URLs
    /youtube\.com\/embed\/([^&\n?#]+)/,
    // YouTube shorts
    /youtube\.com\/shorts\/([^&\n?#]+)/
  ];
  
  for (const pattern of patterns) {
    const match = url.match(pattern);
    if (match) {
      return match[1];
    }
  }
  
  // If no pattern matches, try to extract as video ID directly
  const videoId = url.split('/').pop()?.split('?')[0];
  return videoId || null;
};

export const getYouTubeEmbedUrl = (url) => {
  const videoId = extractYouTubeVideoId(url);
  if (!videoId) return null;
  
  // Return embed URL with parameters for better player experience
  const params = new URLSearchParams({
    rel: '0',           // Don't show related videos
    modestbranding: '1', // Hide YouTube logo
    autohide: '1',       // Autohide controls
    showinfo: '0',       // Don't show video info
    controls: '1',       // Show controls
    fs: '1',            // Allow fullscreen
    cc_load_policy: '1',  // Show captions if available
    hl: 'en'            // Language
  });
  
  return `https://www.youtube.com/embed/${videoId}?${params.toString()}`;
};

export const getYouTubeThumbnailUrl = (url, quality = 'medium') => {
  const videoId = extractYouTubeVideoId(url);
  if (!videoId) return null;
  
  const qualityMap = {
    default: 'default',
    medium: 'mqdefault',
    high: 'hqdefault',
    max: 'maxresdefault'
  };
  
  const qualityKey = qualityMap[quality] || qualityMap.medium;
  return `https://img.youtube.com/vi/${videoId}/${qualityKey}.jpg`;
};

export const isValidYouTubeUrl = (url) => {
  if (!url) return false;
  
  const patterns = [
    /^https?:\/\/(www\.)?youtube\.com\/watch\?v=[\w-]+/,
    /^https?:\/\/(www\.)?youtu\.be\/[\w-]+/,
    /^https?:\/\/(www\.)?youtube\.com\/embed\/[\w-]+/,
    /^https?:\/\/(www\.)?youtube\.com\/shorts\/[\w-]+/
  ];
  
  return patterns.some(pattern => pattern.test(url));
};

export const formatYouTubeDuration = (duration) => {
  if (!duration) return '0:00';
  
  const hours = Math.floor(duration / 60);
  const minutes = duration % 60;
  
  if (hours > 0) {
    return `${hours}h ${minutes}m`;
  }
  
  return `${minutes}m`;
};
