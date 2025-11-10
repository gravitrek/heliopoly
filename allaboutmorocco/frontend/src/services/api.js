import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error);
    return Promise.reject(error);
  }
);

// Categories
export const getCategories = () => api.get('/categories/');
export const getCategory = (slug) => api.get(`/categories/${slug}/`);

// Cities
export const getCities = (params = {}) => api.get('/cities/', { params });
export const getCity = (slug) => api.get(`/cities/${slug}/`);
export const getCityArticles = (slug) => api.get(`/cities/${slug}/articles/`);
export const getCityAttractions = (slug) => api.get(`/cities/${slug}/attractions/`);

// Articles
export const getArticles = (params = {}) => api.get('/articles/', { params });
export const getArticle = (slug) => api.get(`/articles/${slug}/`);
export const getRelatedArticles = (slug) => api.get(`/articles/${slug}/related/`);

// Attractions
export const getAttractions = (params = {}) => api.get('/attractions/', { params });
export const getAttraction = (slug) => api.get(`/attractions/${slug}/`);

// Recipes
export const getRecipes = (params = {}) => api.get('/recipes/', { params });
export const getRecipe = (slug) => api.get(`/recipes/${slug}/`);

// Events
export const getEvents = (params = {}) => api.get('/events/', { params });
export const getEvent = (slug) => api.get(`/events/${slug}/`);

// Accommodations
export const getAccommodations = (params = {}) => api.get('/accommodations/', { params });
export const getAccommodation = (slug) => api.get(`/accommodations/${slug}/`);

// Travel Guides
export const getGuides = (params = {}) => api.get('/guides/', { params });
export const getGuide = (slug) => api.get(`/guides/${slug}/`);

// Sponsors
export const getSponsors = () => api.get('/sponsors/');
export const getSponsorPlacements = (placement_type) =>
  api.get('/sponsor-placements/', { params: { placement_type } });
export const trackSponsorImpression = (slug) =>
  api.post(`/sponsors/${slug}/track_impression/`);
export const trackSponsorClick = (slug) =>
  api.post(`/sponsors/${slug}/track_click/`);

// Sponsorship inquiry
export const submitSponsorInquiry = (data) =>
  api.post('/sponsorship-inquiries/', data);

// Search
export const searchAll = (query) =>
  api.get('/articles/', { params: { search: query } });

export default api;
