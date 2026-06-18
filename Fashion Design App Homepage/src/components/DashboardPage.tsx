import { useState } from 'react';
import { Home, Compass, Plus, MessageCircle, Settings, Search, TrendingUp, Users, Sparkles, User, Bell } from 'lucide-react';
import { ImageWithFallback } from './figma/ImageWithFallback';
import { BackgroundWrapper } from './BackgroundWrapper';
import { ProfilePage } from './ProfilePage';
import { MessagesPage } from './MessagesPage';
import img1 from "figma:asset/2e8da68466447343fa6d7ab75829b5d539602de0.png";
import img2 from "figma:asset/8675460ee76da6f4a078b5f984a17f32517d4b86.png";
import img3 from "figma:asset/03538cbea9425d277f9cd0e178a355f13503b5d9.png";

const outfitPins = [
  {
    id: 1,
    image: img1,
    height: 350,
  },
  {
    id: 2,
    image: img2,
    height: 420,
  },
  {
    id: 3,
    image: img3,
    height: 380,
  },
  {
    id: 4,
    image: 'https://images.unsplash.com/photo-1691689761290-2641cf0fc59a?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxzdHJlZXR3ZWFyJTIwb3V0Zml0fGVufDF8fHx8MTc2NTE3NDY2Nnww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 450,
  },
  {
    id: 5,
    image: 'https://images.unsplash.com/photo-1760083545495-b297b1690672?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxlbGVnYW50JTIwZHJlc3MlMjBvdXRmaXR8ZW58MXx8fHwxNzY1MTc0NjY2fDA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 400,
  },
  {
    id: 6,
    image: 'https://images.unsplash.com/photo-1616877097220-04cecf987924?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxzdW1tZXIlMjBmYXNoaW9uJTIwbG9va3xlbnwxfHx8fDE3NjUxNzQ2NjZ8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 370,
  },
  {
    id: 7,
    image: 'https://images.unsplash.com/photo-1706908431582-df12b1815d50?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHx3aW50ZXIlMjBvdXRmaXQlMjBzdHlsZXxlbnwxfHx8fDE3NjUxNzQ2NjZ8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 430,
  },
  {
    id: 8,
    image: 'https://images.unsplash.com/photo-1762331973879-271d2e5d6590?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxidXNpbmVzcyUyMGNhc3VhbCUyMG91dGZpdHxlbnwxfHx8fDE3NjUxMDE5NzV8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 390,
  },
  {
    id: 9,
    image: 'https://images.unsplash.com/photo-1758900727942-531cea0c8186?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHx0cmVuZHklMjBmYXNoaW9uJTIwbG9va3xlbnwxfHx8fDE3NjUwNzk3ODB8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 360,
  },
  {
    id: 10,
    image: 'https://images.unsplash.com/photo-1526632503813-6f479409d7bf?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxjaGljJTIwb3V0Zml0JTIwc3R5bGV8ZW58MXx8fHwxNzY1MTc0NjY2fDA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 410,
  },
];

const exploreCategories = [
  'For You',
  'Trending',
  'New Designers',
  'Haute Couture',
  'Streetwear',
  'Sustainable',
  'Vintage',
  'Evening Wear'
];

const exploreDesigns = [
  {
    id: 1,
    title: 'Fashion Designer at Work',
    designer: 'Creative Studio',
    category: 'New Designers',
    saves: 3421,
    image: 'https://images.unsplash.com/photo-1617644569393-7b96498e5695?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxmYXNoaW9uJTIwZGVzaWduZXIlMjB3b3JraW5nfGVufDF8fHx8MTc2NTE3Mjg0OXww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 400
  },
  {
    id: 2,
    title: 'Design Sketches Collection',
    designer: 'Atelier Paris',
    category: 'Haute Couture',
    saves: 5678,
    image: 'https://images.unsplash.com/photo-1557777586-f6682739fcf3?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxmYXNoaW9uJTIwc2tldGNoZXMlMjBkZXNpZ25zfGVufDF8fHx8MTc2NTI3MzY5OXww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 350
  },
  {
    id: 3,
    title: 'Runway Fashion Show',
    designer: 'Milano Fashion Week',
    category: 'Trending',
    saves: 8934,
    image: 'https://images.unsplash.com/photo-1762430815620-fcca603c240c?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxydW53YXklMjBmYXNoaW9uJTIwc2hvd3xlbnwxfHx8fDE3NjUyNzM2OTl8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 450
  },
  {
    id: 4,
    title: 'Mood Board Inspiration',
    designer: 'Design Collective',
    category: 'For You',
    saves: 2341,
    image: 'https://images.unsplash.com/photo-1696483797754-45c7aa913724?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxmYXNoaW9uJTIwbW9vZCUyMGJvYXJkfGVufDF8fHx8MTc2NTI1MTQ1MXww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 380
  },
  {
    id: 5,
    title: 'Urban Streetwear',
    designer: 'Marcus Rodriguez',
    category: 'Streetwear',
    saves: 4521,
    image: 'https://images.unsplash.com/photo-1538329972958-465d6d2144ed?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxzdHJlZXR3ZWFyJTIwZmFzaGlvbnxlbnwxfHx8fDE3NjUwOTA4NzR8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 420
  },
  {
    id: 6,
    title: 'Elegant Evening Gown',
    designer: 'Sarah Chen',
    category: 'Evening Wear',
    saves: 6847,
    image: 'https://images.unsplash.com/photo-1763336016192-c7b62602e993?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxlbGVnYW50JTIwZXZlbmluZyUyMGRyZXNzfGVufDF8fHx8MTc2NTEwNDg1NHww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 390
  },
  {
    id: 7,
    title: 'Vintage Revival',
    designer: 'Sophia Anderson',
    category: 'Vintage',
    saves: 3298,
    image: 'https://images.unsplash.com/photo-1476937361516-2eb8cd9b0fa7?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHx2aW50YWdlJTIwZmFzaGlvbiUyMGxvb2t8ZW58MXx8fHwxNzY1MjczNDc0fDA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 410
  },
  {
    id: 8,
    title: 'Sustainable Fashion',
    designer: 'Green Atelier',
    category: 'Sustainable',
    saves: 5123,
    image: 'https://images.unsplash.com/photo-1599674343995-a06e6e50ebad?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxoYXV0ZSUyMGNvdXR1cmUlMjBmYXNoaW9ufGVufDF8fHx8MTc2NTE2MzQ2M3ww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 430
  },
  {
    id: 9,
    title: 'Minimalist Chic',
    designer: 'Oliver Kim',
    category: 'For You',
    saves: 3287,
    image: 'https://images.unsplash.com/photo-1504198458649-3128b932f49e?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxtaW5pbWFsaXN0JTIwZmFzaGlvbiUyMG91dGZpdHxlbnwxfHx8fDE3NjUyMjU2NDF8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 360
  },
  {
    id: 10,
    title: 'Bohemian Dreams',
    designer: 'Luna Martinez',
    category: 'For You',
    saves: 2654,
    image: 'https://images.unsplash.com/photo-1510678960173-b52e15cbcfb4?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxib2hlbWlhbiUyMGZhc2hpb24lMjBzdHlsZXxlbnwxfHx8fDE3NjUxODQwMjl8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 395
  },
  {
    id: 11,
    title: 'Active Performance',
    designer: 'Ryan Mitchell',
    category: 'Streetwear',
    saves: 4567,
    image: 'https://images.unsplash.com/photo-1758745369561-e963bc5202fe?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxhdGhsZXRpYyUyMHdlYXIlMjBmYXNoaW9ufGVufDF8fHx8MTc2NTI2OTQ1OXww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 440
  },
  {
    id: 12,
    title: 'Winter Elegance',
    designer: 'Nina Petrova',
    category: 'Sustainable',
    saves: 3142,
    image: 'https://images.unsplash.com/photo-1645606491757-bac7cd8e55b3?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHx3aW50ZXIlMjBjb2F0JTIwZmFzaGlvbnxlbnwxfHx8fDE3NjUyMTE0Mjd8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral',
    height: 375
  }
];

export function DashboardPage() {
  const [searchQuery, setSearchQuery] = useState('');
  const [activePage, setActivePage] = useState<'home' | 'explore' | 'create' | 'account' | 'notifications' | 'messages' | 'settings'>('home');
  const [selectedCategory, setSelectedCategory] = useState('For You');
  const [isLaunching, setIsLaunching] = useState(false);

  const launchDesimorph = async () => {
    setIsLaunching(true);
    console.log('Attempting to launch Desimorph...');
    
    try {
      console.log('Sending POST request to http://localhost:5000/api/launch-studio');
      
      const response = await fetch('http://localhost:5000/api/launch-studio', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
      });
      
      console.log('Response status:', response.status);
      
      const data = await response.json();
      console.log('Response data:', data);
      
      if (data.success) {
        alert('Desimorph launched successfully!\n\nProcess ID: ' + data.pid + '\n\nCheck if the Python window appeared. If not, check the Flask server terminal for errors.');
      } else {
        console.error('Launch failed:', data);
        alert('Failed to launch studio!\n\nError: ' + data.error + '\n\nCheck browser console (F12) for more details.');
        if (data.traceback) {
          console.error('Traceback:', data.traceback);
        }
      }
    } catch (error) {
      console.error('Launch error:', error);
      alert('Error launching studio: ' + error + '\n\nMake sure Flask server is running on http://localhost:5000\n\nCheck browser console (F12) for more details.');
    } finally {
      setIsLaunching(false);
    }
  };

  const filteredExploreDesigns = exploreDesigns.filter(design => 
    selectedCategory === 'For You' || design.category === selectedCategory
  );

  return (
    <BackgroundWrapper>
      <div className="flex h-screen">
        {/* Sidebar */}
        <div className="w-20 bg-white border-r border-gray-200 flex flex-col items-center py-6 gap-6">
          {/* Logo */}
          <div className="w-12 h-12 bg-gradient-to-br from-purple-600 to-pink-600 rounded-full flex items-center justify-center mb-4">
            <span className="text-white text-xl">D</span>
          </div>

          {/* Navigation Icons */}
          <button 
            onClick={() => setActivePage('home')}
            className={`w-12 h-12 flex items-center justify-center rounded-xl transition-colors ${
              activePage === 'home' ? 'bg-purple-100' : 'hover:bg-gray-100'
            }`}
          >
            <Home className={`w-6 h-6 ${activePage === 'home' ? 'text-purple-600' : 'text-gray-600'}`} />
          </button>

          <button 
            onClick={() => setActivePage('explore')}
            className={`w-12 h-12 flex items-center justify-center rounded-xl transition-colors ${
              activePage === 'explore' ? 'bg-purple-100' : 'hover:bg-gray-100'
            }`}
          >
            <Compass className={`w-6 h-6 ${activePage === 'explore' ? 'text-purple-600' : 'text-gray-600'}`} />
          </button>

          <button 
            onClick={() => setActivePage('create')}
            className={`w-12 h-12 flex items-center justify-center rounded-xl transition-colors ${
              activePage === 'create' ? 'bg-purple-100' : 'hover:bg-gray-100'
            }`}
          >
            <Plus className={`w-6 h-6 ${activePage === 'create' ? 'text-purple-600' : 'text-gray-600'}`} />
          </button>

          <button 
            onClick={() => setActivePage('account')}
            className={`w-12 h-12 flex items-center justify-center rounded-xl transition-colors ${
              activePage === 'account' ? 'bg-purple-100' : 'hover:bg-gray-100'
            }`}
          >
            <User className={`w-6 h-6 ${activePage === 'account' ? 'text-purple-600' : 'text-gray-600'}`} />
          </button>

          <button 
            onClick={() => setActivePage('notifications')}
            className={`w-12 h-12 flex items-center justify-center rounded-xl transition-colors ${
              activePage === 'notifications' ? 'bg-purple-100' : 'hover:bg-gray-100'
            }`}
          >
            <Bell className={`w-6 h-6 ${activePage === 'notifications' ? 'text-purple-600' : 'text-gray-600'}`} />
          </button>

          <button 
            onClick={() => setActivePage('messages')}
            className={`w-12 h-12 flex items-center justify-center rounded-xl transition-colors ${
              activePage === 'messages' ? 'bg-purple-100' : 'hover:bg-gray-100'
            }`}
          >
            <MessageCircle className={`w-6 h-6 ${activePage === 'messages' ? 'text-purple-600' : 'text-gray-600'}`} />
          </button>

          {/* Settings at bottom */}
          <div className="mt-auto">
            <button 
              onClick={() => setActivePage('settings')}
              className={`w-12 h-12 flex items-center justify-center rounded-xl transition-colors ${
                activePage === 'settings' ? 'bg-purple-100' : 'hover:bg-gray-100'
              }`}
            >
              <Settings className={`w-6 h-6 ${activePage === 'settings' ? 'text-purple-600' : 'text-gray-600'}`} />
            </button>
          </div>
        </div>

        {/* Main Content */}
        <div className="flex-1 overflow-hidden">
          {/* Content Area */}
          {activePage === 'home' && (
            <div className="h-screen overflow-y-auto px-4 py-6">
              <div className="max-w-7xl mx-auto">
                <div className="columns-2 md:columns-3 lg:columns-4 xl:columns-5 gap-4">
                  {outfitPins.map((pin) => (
                    <div
                      key={pin.id}
                      className="mb-4 break-inside-avoid group cursor-pointer"
                    >
                      <div className="relative rounded-2xl overflow-hidden hover:opacity-90 transition-opacity">
                        {typeof pin.image === 'string' ? (
                          <ImageWithFallback
                            src={pin.image}
                            alt="Fashion outfit"
                            className="w-full object-cover"
                            style={{ height: `${pin.height}px` }}
                          />
                        ) : (
                          <img
                            src={pin.image}
                            alt="Fashion outfit"
                            className="w-full object-cover"
                            style={{ height: `${pin.height}px` }}
                          />
                        )}
                        <div className="absolute inset-0 bg-black bg-opacity-0 group-hover:bg-opacity-20 transition-all duration-200" />
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}

          {activePage === 'explore' && (
            <div className="h-screen overflow-y-auto">
              {/* Search Bar */}
              <div className="bg-white border-b border-gray-200 px-6 py-4">
                <div className="max-w-2xl mx-auto">
                  <div className="relative">
                    <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
                    <input
                      type="text"
                      placeholder="Search designs, designers..."
                      value={searchQuery}
                      onChange={(e) => setSearchQuery(e.target.value)}
                      className="w-full pl-12 pr-4 py-3 bg-gray-100 rounded-full focus:outline-none focus:ring-2 focus:ring-purple-500"
                    />
                  </div>
                </div>
              </div>

              {/* Header Section */}
              <div className="bg-gradient-to-r from-purple-50 to-pink-50 px-8 py-12 border-b border-gray-200">
                <div className="max-w-7xl mx-auto">
                  <div className="flex items-center gap-3 mb-4">
                    <Sparkles className="w-8 h-8 text-purple-600" />
                    <h1 className="text-4xl text-gray-900">Explore Designs</h1>
                  </div>
                  <p className="text-xl text-gray-600">
                    Discover trending fashion designs from our creative community
                  </p>
                </div>
              </div>

              {/* Categories */}
              <div className="bg-white border-b border-gray-200 px-8 py-4">
                <div className="max-w-7xl mx-auto">
                  <div className="flex items-center gap-3 overflow-x-auto pb-2">
                    {exploreCategories.map((category) => (
                      <button
                        key={category}
                        onClick={() => setSelectedCategory(category)}
                        className={`px-6 py-2 rounded-full whitespace-nowrap transition-colors ${
                          selectedCategory === category
                            ? 'bg-purple-600 text-white'
                            : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                        }`}
                      >
                        {category}
                      </button>
                    ))}
                  </div>
                </div>
              </div>

              {/* Trending Section */}
              <div className="px-8 py-8 bg-white">
                <div className="max-w-7xl mx-auto">
                  <div className="flex items-center gap-3 mb-6">
                    <TrendingUp className="w-6 h-6 text-purple-600" />
                    <h2 className="text-2xl text-gray-900">Trending Now</h2>
                  </div>
                  <div className="grid grid-cols-3 gap-4 mb-8">
                    <div className="bg-gradient-to-br from-purple-100 to-purple-50 rounded-xl p-4 border border-purple-200">
                      <div className="text-purple-600 mb-1">#1 Trending</div>
                      <div className="text-gray-900">Minimalist Elegance</div>
                      <div className="text-sm text-gray-600 mt-1">8.2K saves</div>
                    </div>
                    <div className="bg-gradient-to-br from-pink-100 to-pink-50 rounded-xl p-4 border border-pink-200">
                      <div className="text-pink-600 mb-1">#2 Trending</div>
                      <div className="text-gray-900">Sustainable Fashion</div>
                      <div className="text-sm text-gray-600 mt-1">6.5K saves</div>
                    </div>
                    <div className="bg-gradient-to-br from-blue-100 to-blue-50 rounded-xl p-4 border border-blue-200">
                      <div className="text-blue-600 mb-1">#3 Trending</div>
                      <div className="text-gray-900">Bold Patterns</div>
                      <div className="text-sm text-gray-600 mt-1">5.9K saves</div>
                    </div>
                  </div>
                </div>
              </div>

              {/* Design Grid */}
              <div className="px-8 py-6 bg-gray-50">
                <div className="max-w-7xl mx-auto">
                  <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
                    {filteredExploreDesigns.map((design) => (
                      <div
                        key={design.id}
                        className="group cursor-pointer bg-white rounded-2xl overflow-hidden shadow-sm hover:shadow-xl transition-shadow"
                      >
                        <div className="relative overflow-hidden">
                          <ImageWithFallback
                            src={design.image}
                            alt={design.title}
                            className="w-full object-cover group-hover:scale-105 transition-transform duration-300"
                            style={{ height: `${design.height}px` }}
                          />
                          <div className="absolute top-3 right-3 bg-white/90 backdrop-blur-sm px-3 py-1 rounded-full text-sm">
                            {design.saves.toLocaleString()} saves
                          </div>
                        </div>
                        <div className="p-4">
                          <h3 className="text-gray-900 mb-1">{design.title}</h3>
                          <div className="flex items-center justify-between">
                            <span className="text-sm text-gray-600">by {design.designer}</span>
                            <span className="text-xs text-purple-600 bg-purple-50 px-2 py-1 rounded">
                              {design.category}
                            </span>
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>
          )}

          {activePage === 'create' && (
            <div className="h-[calc(100vh-73px)] flex items-center justify-center">
              <div className="text-center">
                <Plus className="w-16 h-16 text-purple-600 mx-auto mb-4" />
                <h2 className="text-3xl text-gray-900 mb-2">Create New Design</h2>
                <p className="text-gray-600 mb-8">Start creating your fashion masterpiece</p>
                <button
                  onClick={launchDesimorph}
                  disabled={isLaunching}
                  className="bg-gradient-to-r from-purple-600 to-pink-600 text-white px-8 py-4 rounded-xl hover:opacity-90 transition-opacity disabled:opacity-50 disabled:cursor-not-allowed shadow-lg"
                >
                  {isLaunching ? 'Launching...' : 'Launch Desimorph'}
                </button>
              </div>
            </div>
          )}

          {activePage === 'account' && (
            <ProfilePage onNavigateHome={() => setActivePage('home')} />
          )}

          {activePage === 'notifications' && (
            <div className="h-[calc(100vh-73px)] flex items-center justify-center">
              <div className="text-center">
                <Bell className="w-16 h-16 text-purple-600 mx-auto mb-4" />
                <h2 className="text-3xl text-gray-900 mb-2">Notifications</h2>
                <p className="text-gray-600">Stay updated with the latest news and alerts</p>
              </div>
            </div>
          )}

          {activePage === 'messages' && (
            <MessagesPage onNavigateHome={() => setActivePage('home')} />
          )}

          {activePage === 'settings' && (
            <div className="h-[calc(100vh-73px)] flex items-center justify-center">
              <div className="text-center">
                <Settings className="w-16 h-16 text-purple-600 mx-auto mb-4" />
                <h2 className="text-3xl text-gray-900 mb-2">Settings</h2>
                <p className="text-gray-600">Manage your account and preferences</p>
              </div>
            </div>
          )}
        </div>
      </div>
    </BackgroundWrapper>
  );
}