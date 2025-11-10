import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ToastContainer } from 'react-toastify';
import 'react-toastify/dist/ReactToastify.css';

// Layout
import Header from './components/Header';
import Footer from './components/Footer';

// Pages
import Home from './pages/Home';
import Cities from './pages/Cities';
import CityDetail from './pages/CityDetail';
import Articles from './pages/Articles';
import ArticleDetail from './pages/ArticleDetail';
import Attractions from './pages/Attractions';
import AttractionDetail from './pages/AttractionDetail';
import Recipes from './pages/Recipes';
import RecipeDetail from './pages/RecipeDetail';
import Events from './pages/Events';
import EventDetail from './pages/EventDetail';
import Accommodations from './pages/Accommodations';
import AccommodationDetail from './pages/AccommodationDetail';
import Guides from './pages/Guides';
import GuideDetail from './pages/GuideDetail';
import Search from './pages/Search';
import About from './pages/About';
import Contact from './pages/Contact';
import Sponsors from './pages/Sponsors';

function App() {
  return (
    <Router>
      <div className="min-h-screen flex flex-col">
        <Header />
        <main className="flex-grow">
          <Routes>
            <Route path="/" element={<Home />} />

            {/* Cities */}
            <Route path="/cities" element={<Cities />} />
            <Route path="/cities/:slug" element={<CityDetail />} />

            {/* Articles */}
            <Route path="/articles" element={<Articles />} />
            <Route path="/articles/:slug" element={<ArticleDetail />} />

            {/* Attractions */}
            <Route path="/attractions" element={<Attractions />} />
            <Route path="/attractions/:slug" element={<AttractionDetail />} />

            {/* Recipes */}
            <Route path="/recipes" element={<Recipes />} />
            <Route path="/recipes/:slug" element={<RecipeDetail />} />

            {/* Events */}
            <Route path="/events" element={<Events />} />
            <Route path="/events/:slug" element={<EventDetail />} />

            {/* Accommodations */}
            <Route path="/accommodations" element={<Accommodations />} />
            <Route path="/accommodations/:slug" element={<AccommodationDetail />} />

            {/* Guides */}
            <Route path="/guides" element={<Guides />} />
            <Route path="/guides/:slug" element={<GuideDetail />} />

            {/* Other pages */}
            <Route path="/search" element={<Search />} />
            <Route path="/about" element={<About />} />
            <Route path="/contact" element={<Contact />} />
            <Route path="/sponsors" element={<Sponsors />} />
          </Routes>
        </main>
        <Footer />
        <ToastContainer position="bottom-right" />
      </div>
    </Router>
  );
}

export default App;
