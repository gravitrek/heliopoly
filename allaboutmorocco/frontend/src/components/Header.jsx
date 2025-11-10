import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { FiSearch, FiMenu, FiX } from 'react-icons/fi';

const Header = () => {
  const [isMenuOpen, setIsMenuOpen] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');
  const navigate = useNavigate();

  const handleSearch = (e) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      navigate(`/search?q=${encodeURIComponent(searchQuery)}`);
      setSearchQuery('');
    }
  };

  const menuItems = [
    { label: 'Home', path: '/' },
    { label: 'Cities', path: '/cities' },
    { label: 'Articles', path: '/articles' },
    { label: 'Attractions', path: '/attractions' },
    { label: 'Recipes', path: '/recipes' },
    { label: 'Events', path: '/events' },
    { label: 'Accommodations', path: '/accommodations' },
    { label: 'Travel Guides', path: '/guides' },
  ];

  return (
    <header className="bg-white shadow-md sticky top-0 z-50">
      {/* Top Bar */}
      <div className="morocco-gradient text-white py-2">
        <div className="container mx-auto px-4 flex justify-between items-center text-sm">
          <div>
            <span className="mr-4">🇲🇦 Your Complete Guide to Morocco</span>
          </div>
          <div className="flex space-x-4">
            <Link to="/about" className="hover:underline">
              About
            </Link>
            <Link to="/contact" className="hover:underline">
              Contact
            </Link>
            <Link to="/sponsors" className="hover:underline">
              Advertise
            </Link>
          </div>
        </div>
      </div>

      {/* Main Header */}
      <div className="container mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          {/* Logo */}
          <Link to="/" className="flex items-center space-x-3">
            <div className="text-3xl">🇲🇦</div>
            <div>
              <h1 className="text-2xl font-bold text-morocco-red">
                All About Morocco
              </h1>
              <p className="text-xs text-gray-600">
                Your Comprehensive Morocco Guide
              </p>
            </div>
          </Link>

          {/* Desktop Navigation */}
          <nav className="hidden lg:flex items-center space-x-6">
            {menuItems.map((item) => (
              <Link
                key={item.path}
                to={item.path}
                className="text-gray-700 hover:text-morocco-red transition-colors font-medium"
              >
                {item.label}
              </Link>
            ))}
          </nav>

          {/* Search */}
          <form onSubmit={handleSearch} className="hidden md:flex items-center">
            <input
              type="text"
              placeholder="Search Morocco..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="px-4 py-2 border border-gray-300 rounded-l-lg focus:outline-none focus:border-morocco-red"
            />
            <button
              type="submit"
              className="bg-morocco-red text-white px-4 py-2 rounded-r-lg hover:bg-red-700 transition-colors"
            >
              <FiSearch className="text-xl" />
            </button>
          </form>

          {/* Mobile Menu Button */}
          <button
            className="lg:hidden text-2xl"
            onClick={() => setIsMenuOpen(!isMenuOpen)}
          >
            {isMenuOpen ? <FiX /> : <FiMenu />}
          </button>
        </div>

        {/* Mobile Search */}
        <form onSubmit={handleSearch} className="md:hidden mt-4">
          <div className="flex">
            <input
              type="text"
              placeholder="Search Morocco..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="flex-1 px-4 py-2 border border-gray-300 rounded-l-lg focus:outline-none focus:border-morocco-red"
            />
            <button
              type="submit"
              className="bg-morocco-red text-white px-4 py-2 rounded-r-lg"
            >
              <FiSearch />
            </button>
          </div>
        </form>
      </div>

      {/* Mobile Menu */}
      {isMenuOpen && (
        <div className="lg:hidden border-t border-gray-200">
          <nav className="container mx-auto px-4 py-4 space-y-2">
            {menuItems.map((item) => (
              <Link
                key={item.path}
                to={item.path}
                className="block py-2 text-gray-700 hover:text-morocco-red transition-colors"
                onClick={() => setIsMenuOpen(false)}
              >
                {item.label}
              </Link>
            ))}
          </nav>
        </div>
      )}
    </header>
  );
};

export default Header;
