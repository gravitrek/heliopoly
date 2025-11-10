import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { getCities } from '../services/api';

const Cities = () => {
  const [cities, setCities] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchCities = async () => {
      try {
        const response = await getCities();
        setCities(response.data.results || []);
      } catch (error) {
        console.error('Error fetching cities:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchCities();
  }, []);

  if (loading) return <div className="container mx-auto px-4 py-12 text-center">Loading...</div>;

  return (
    <div className="container mx-auto px-4 py-12">
      <h1 className="text-4xl font-bold mb-8">Morocco's Cities & Regions</h1>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {cities.map((city) => (
          <Link key={city.id} to={`/cities/${city.slug}`} className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition-shadow">
            <div className="h-48 bg-gradient-to-r from-morocco-red to-morocco-green flex items-center justify-center text-white text-6xl">
              🏙️
            </div>
            <div className="p-4">
              <h3 className="text-xl font-bold mb-2">{city.name}</h3>
              <p className="text-gray-600 text-sm mb-2">{city.region}</p>
              <p className="text-gray-700 line-clamp-3">{city.short_description}</p>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
};

export default Cities;
