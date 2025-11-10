import { useState, useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';
import { searchAll } from '../services/api';

const Search = () => {
  const [searchParams] = useSearchParams();
  const [results, setResults] = useState([]);
  const query = searchParams.get('q');

  useEffect(() => {
    if (query) {
      searchAll(query).then(res => setResults(res.data.results || []));
    }
  }, [query]);

  return (
    <div className="container mx-auto px-4 py-12">
      <h1 className="text-4xl font-bold mb-8">Search Results for "{query}"</h1>
      <p>{results.length} results found</p>
    </div>
  );
};

export default Search;
