import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  getCities,
  getArticles,
  getAttractions,
  getRecipes,
  getSponsorPlacements,
} from '../services/api';
import { FiMapPin, FiBook, FiCompass, FiCalendar } from 'react-icons/fi';

const Home = () => {
  const [featuredCities, setFeaturedCities] = useState([]);
  const [featuredArticles, setFeaturedArticles] = useState([]);
  const [featuredAttractions, setFeaturedAttractions] = useState([]);
  const [featuredRecipes, setFeaturedRecipes] = useState([]);
  const [sponsors, setSponsors] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [cities, articles, attractions, recipes, sponsorData] = await Promise.all([
          getCities({ is_featured: true }),
          getArticles({ is_featured: true }),
          getAttractions({ is_featured: true }),
          getRecipes({ is_featured: true }),
          getSponsorPlacements('homepage_hero'),
        ]);

        setFeaturedCities(cities.data.results?.slice(0, 6) || []);
        setFeaturedArticles(articles.data.results?.slice(0, 6) || []);
        setFeaturedAttractions(attractions.data.results?.slice(0, 6) || []);
        setFeaturedRecipes(recipes.data.results?.slice(0, 4) || []);
        setSponsors(sponsorData.data.results || []);
      } catch (error) {
        console.error('Error fetching homepage data:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <div className="text-6xl mb-4">🇲🇦</div>
          <p className="text-xl text-gray-600">Loading...</p>
        </div>
      </div>
    );
  }

  return (
    <div>
      {/* Hero Section */}
      <section className="morocco-gradient text-white py-20 morocco-pattern">
        <div className="container mx-auto px-4 text-center">
          <h1 className="text-5xl md:text-6xl font-bold mb-6">
            Discover Morocco
          </h1>
          <p className="text-xl md:text-2xl mb-8 max-w-3xl mx-auto">
            Your comprehensive guide to exploring the magic of Morocco - from imperial
            cities to Sahara dunes, ancient medinas to modern culture
          </p>
          <div className="flex flex-wrap justify-center gap-4">
            <Link
              to="/cities"
              className="bg-white text-morocco-red px-8 py-3 rounded-lg font-bold hover:bg-gray-100 transition-colors"
            >
              Explore Cities
            </Link>
            <Link
              to="/guides"
              className="bg-morocco-green text-white px-8 py-3 rounded-lg font-bold hover:bg-green-800 transition-colors"
            >
              Travel Guides
            </Link>
          </div>
        </div>
      </section>

      {/* Sponsor Banner */}
      {sponsors.length > 0 && (
        <section className="bg-gray-100 py-4">
          <div className="container mx-auto px-4">
            <div className="flex items-center justify-center space-x-8">
              {sponsors.map((placement) => (
                <a
                  key={placement.id}
                  href={placement.sponsor.target_url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="hover:opacity-80 transition-opacity"
                >
                  <img
                    src={placement.sponsor.logo}
                    alt={placement.sponsor.name}
                    className="h-12 object-contain"
                  />
                </a>
              ))}
            </div>
          </div>
        </section>
      )}

      <div className="container mx-auto px-4 py-12">
        {/* Quick Links */}
        <section className="mb-16">
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            <Link
              to="/cities"
              className="bg-gradient-to-br from-red-500 to-red-600 text-white p-6 rounded-lg hover:shadow-lg transition-shadow"
            >
              <FiMapPin className="text-4xl mb-3" />
              <h3 className="text-xl font-bold mb-2">Cities & Regions</h3>
              <p className="text-sm opacity-90">
                Explore Morocco's diverse cities and regions
              </p>
            </Link>

            <Link
              to="/attractions"
              className="bg-gradient-to-br from-blue-500 to-blue-600 text-white p-6 rounded-lg hover:shadow-lg transition-shadow"
            >
              <FiCompass className="text-4xl mb-3" />
              <h3 className="text-xl font-bold mb-2">Attractions</h3>
              <p className="text-sm opacity-90">
                Discover UNESCO sites and hidden gems
              </p>
            </Link>

            <Link
              to="/articles"
              className="bg-gradient-to-br from-green-500 to-green-600 text-white p-6 rounded-lg hover:shadow-lg transition-shadow"
            >
              <FiBook className="text-4xl mb-3" />
              <h3 className="text-xl font-bold mb-2">Articles & Guides</h3>
              <p className="text-sm opacity-90">
                Read expert travel tips and cultural insights
              </p>
            </Link>

            <Link
              to="/events"
              className="bg-gradient-to-br from-purple-500 to-purple-600 text-white p-6 rounded-lg hover:shadow-lg transition-shadow"
            >
              <FiCalendar className="text-4xl mb-3" />
              <h3 className="text-xl font-bold mb-2">Events & Festivals</h3>
              <p className="text-sm opacity-90">
                Experience Morocco's vibrant culture
              </p>
            </Link>
          </div>
        </section>

        {/* Featured Cities */}
        <section className="mb-16">
          <div className="flex justify-between items-center mb-6">
            <h2 className="text-3xl font-bold">Featured Cities</h2>
            <Link to="/cities" className="text-morocco-red hover:underline">
              View All →
            </Link>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {featuredCities.map((city) => (
              <Link
                key={city.id}
                to={`/cities/${city.slug}`}
                className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition-shadow"
              >
                <div className="h-48 bg-gradient-to-r from-morocco-red to-morocco-green flex items-center justify-center text-white text-6xl">
                  🏙️
                </div>
                <div className="p-4">
                  <h3 className="text-xl font-bold mb-2">{city.name}</h3>
                  <p className="text-gray-600 text-sm mb-2">{city.region}</p>
                  <p className="text-gray-700 line-clamp-2">
                    {city.short_description}
                  </p>
                  <div className="mt-3 flex items-center text-sm text-gray-500">
                    <span>👁️ {city.view_count.toLocaleString()} views</span>
                  </div>
                </div>
              </Link>
            ))}
          </div>
        </section>

        {/* Featured Articles */}
        <section className="mb-16">
          <div className="flex justify-between items-center mb-6">
            <h2 className="text-3xl font-bold">Latest Articles</h2>
            <Link to="/articles" className="text-morocco-red hover:underline">
              View All →
            </Link>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {featuredArticles.map((article) => (
              <Link
                key={article.id}
                to={`/articles/${article.slug}`}
                className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition-shadow"
              >
                <div className="h-48 bg-gray-200 flex items-center justify-center text-6xl">
                  📰
                </div>
                <div className="p-4">
                  <div className="text-xs text-morocco-red font-semibold mb-2">
                    {article.category_name}
                  </div>
                  <h3 className="text-lg font-bold mb-2 line-clamp-2">
                    {article.title}
                  </h3>
                  <p className="text-gray-700 text-sm line-clamp-3">
                    {article.excerpt}
                  </p>
                  <div className="mt-3 flex items-center justify-between text-xs text-gray-500">
                    <span>By {article.author_name}</span>
                    <span>👁️ {article.view_count.toLocaleString()}</span>
                  </div>
                </div>
              </Link>
            ))}
          </div>
        </section>

        {/* Featured Attractions */}
        <section className="mb-16">
          <div className="flex justify-between items-center mb-6">
            <h2 className="text-3xl font-bold">Must-See Attractions</h2>
            <Link to="/attractions" className="text-morocco-red hover:underline">
              View All →
            </Link>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {featuredAttractions.map((attraction) => (
              <Link
                key={attraction.id}
                to={`/attractions/${attraction.slug}`}
                className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition-shadow"
              >
                <div className="h-48 bg-gradient-to-r from-blue-400 to-blue-600 flex items-center justify-center text-white text-6xl">
                  🏛️
                </div>
                <div className="p-4">
                  <h3 className="text-lg font-bold mb-2">{attraction.name}</h3>
                  <p className="text-gray-600 text-sm mb-2">{attraction.city_name}</p>
                  <p className="text-gray-700 text-sm line-clamp-2">
                    {attraction.short_description}
                  </p>
                  <div className="mt-3 flex items-center justify-between">
                    <span className="text-yellow-500">
                      ⭐ {attraction.rating}
                    </span>
                    <span className="text-xs text-gray-500">
                      {attraction.attraction_type}
                    </span>
                  </div>
                </div>
              </Link>
            ))}
          </div>
        </section>

        {/* Featured Recipes */}
        <section className="mb-16">
          <div className="flex justify-between items-center mb-6">
            <h2 className="text-3xl font-bold">Moroccan Cuisine</h2>
            <Link to="/recipes" className="text-morocco-red hover:underline">
              View All →
            </Link>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {featuredRecipes.map((recipe) => (
              <Link
                key={recipe.id}
                to={`/recipes/${recipe.slug}`}
                className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition-shadow"
              >
                <div className="h-40 bg-gradient-to-r from-orange-400 to-red-500 flex items-center justify-center text-white text-5xl">
                  🍽️
                </div>
                <div className="p-4">
                  <h3 className="font-bold mb-2 line-clamp-2">{recipe.name}</h3>
                  <div className="flex items-center justify-between text-xs text-gray-600">
                    <span>⏱️ {recipe.prep_time + recipe.cook_time} min</span>
                    <span className="text-yellow-500">⭐ {recipe.rating}</span>
                  </div>
                  <div className="mt-2">
                    <span className="inline-block bg-gray-200 text-gray-700 text-xs px-2 py-1 rounded">
                      {recipe.difficulty}
                    </span>
                  </div>
                </div>
              </Link>
            ))}
          </div>
        </section>

        {/* CTA Section */}
        <section className="bg-gradient-to-r from-morocco-red to-morocco-green text-white rounded-lg p-12 text-center">
          <h2 className="text-3xl font-bold mb-4">Plan Your Morocco Adventure</h2>
          <p className="text-lg mb-6 max-w-2xl mx-auto">
            Get expert travel guides, insider tips, and comprehensive information to
            make your Morocco trip unforgettable.
          </p>
          <Link
            to="/guides"
            className="inline-block bg-white text-morocco-red px-8 py-3 rounded-lg font-bold hover:bg-gray-100 transition-colors"
          >
            Browse Travel Guides
          </Link>
        </section>
      </div>
    </div>
  );
};

export default Home;
