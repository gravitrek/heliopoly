import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { getAccommodations } from '../services/api';

const Accommodations = () => {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getAccommodations().then(res => {
      setItems(res.data.results || []);
      setLoading(false);
    }).catch(err => {
      console.error(err);
      setLoading(false);
    });
  }, []);

  if (loading) return <div className="container mx-auto px-4 py-12 text-center">Loading...</div>;

  return (
    <div className="container mx-auto px-4 py-12">
      <h1 className="text-4xl font-bold mb-8">Accommodations</h1>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {items.map(item => (
          <Link key={item.id} to={`/accommodations/${item.slug}`} className="bg-white rounded-lg shadow-md p-6 hover:shadow-xl">
            <h3 className="text-xl font-bold mb-2">{item.name || item.title}</h3>
            <p className="text-gray-600 line-clamp-3">{item.short_description || item.excerpt}</p>
          </Link>
        ))}
      </div>
    </div>
  );
};

export default Accommodations;
