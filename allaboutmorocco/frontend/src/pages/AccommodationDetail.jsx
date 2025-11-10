import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { getAccommodation } from '../services/api';

const AccommodationDetail = () => {
  const { slug } = useParams();
  const [item, setItem] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getAccommodation(slug).then(res => {
      setItem(res.data);
      setLoading(false);
    }).catch(err => {
      console.error(err);
      setLoading(false);
    });
  }, [slug]);

  if (loading) return <div className="container mx-auto px-4 py-12 text-center">Loading...</div>;
  if (!item) return <div className="container mx-auto px-4 py-12 text-center">Not found</div>;

  return (
    <div className="container mx-auto px-4 py-12 max-w-4xl">
      <h1 className="text-4xl font-bold mb-4">{item.name || item.title}</h1>
      <div className="prose max-w-none" dangerouslySetInnerHTML={{ __html: item.description || item.content }} />
    </div>
  );
};

export default AccommodationDetail;
