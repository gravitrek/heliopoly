import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { getCity } from '../services/api';

const CityDetail = () => {
  const { slug } = useParams();
  const [city, setCity] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchCity = async () => {
      try {
        const response = await getCity(slug);
        setCity(response.data);
      } catch (error) {
        console.error('Error fetching city:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchCity();
  }, [slug]);

  if (loading) return <div className="container mx-auto px-4 py-12 text-center">Loading...</div>;
  if (!city) return <div className="container mx-auto px-4 py-12 text-center">City not found</div>;

  return (
    <div className="container mx-auto px-4 py-12">
      <h1 className="text-4xl font-bold mb-4">{city.name}</h1>
      <p className="text-xl text-gray-600 mb-6">{city.region}</p>
      <div className="prose max-w-none" dangerouslySetInnerHTML={{ __html: city.description }} />

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-8">
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="font-bold mb-2">Population</h3>
          <p>{city.population?.toLocaleString()}</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="font-bold mb-2">Climate</h3>
          <p>{city.climate_type}</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="font-bold mb-2">Best Time to Visit</h3>
          <p>{city.best_time_to_visit}</p>
        </div>
      </div>
    </div>
  );
};

export default CityDetail;
