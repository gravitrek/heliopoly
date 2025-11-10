import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { getArticles } from '../services/api';

const Articles = () => {
  const [articles, setArticles] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getArticles().then(res => {
      setArticles(res.data.results || []);
      setLoading(false);
    }).catch(err => {
      console.error(err);
      setLoading(false);
    });
  }, []);

  if (loading) return <div className="container mx-auto px-4 py-12 text-center">Loading...</div>;

  return (
    <div className="container mx-auto px-4 py-12">
      <h1 className="text-4xl font-bold mb-8">Articles & Blog</h1>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {articles.map(article => (
          <Link key={article.id} to={`/articles/${article.slug}`} className="bg-white rounded-lg shadow-md p-6 hover:shadow-xl">
            <h3 className="text-xl font-bold mb-2">{article.title}</h3>
            <p className="text-gray-600 line-clamp-3">{article.excerpt}</p>
            <div className="mt-4 text-sm text-gray-500">By {article.author_name}</div>
          </Link>
        ))}
      </div>
    </div>
  );
};

export default Articles;
