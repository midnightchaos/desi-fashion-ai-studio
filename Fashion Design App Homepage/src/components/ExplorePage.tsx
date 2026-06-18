import { ImageWithFallback } from './figma/ImageWithFallback';
import { Search, Filter, TrendingUp } from 'lucide-react';
import { useState } from 'react';
import { BackgroundWrapper } from './BackgroundWrapper';

const categories = [
  'All Designs',
  'Evening Wear',
  'Streetwear',
  'Formal Wear',
  'Casual Wear',
  'Haute Couture',
  'Summer Collection',
  'Winter Styles',
  'Athletic Wear',
  'Vintage',
  'Bohemian'
];

const designs = [
  {
    id: 1,
    title: 'Elegant Evening Gown',
    category: 'Evening Wear',
    designer: 'Sarah Chen',
    likes: 2847,
    image: 'https://images.unsplash.com/photo-1763336016192-c7b62602e993?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxlbGVnYW50JTIwZXZlbmluZyUyMGRyZXNzfGVufDF8fHx8MTc2NTEwNDg1NHww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral'
  },
  {
    id: 2,
    title: 'Urban Streetwear',
    category: 'Streetwear',
    designer: 'Marcus Rodriguez',
    likes: 3521,
    image: 'https://images.unsplash.com/photo-1538329972958-465d6d2144ed?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxzdHJlZXR3ZWFyJTIwZmFzaGlvbnxlbnwxfHx8fDE3NjUwOTA4NzR8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral'
  },
  {
    id: 3,
    title: 'Executive Formal Suit',
    category: 'Formal Wear',
    designer: 'James Liu',
    likes: 1956,
    image: 'https://images.unsplash.com/photo-1760328249114-9010f6065b33?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxmb3JtYWwlMjBzdWl0JTIwZmFzaGlvbnxlbnwxfHx8fDE3NjUxMDY1NDN8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral'
  },
  {
    id: 4,
    title: 'Casual Summer Vibes',
    category: 'Casual Wear',
    designer: 'Emma Thompson',
    likes: 4123,
    image: 'https://images.unsplash.com/photo-1655286881878-86ac4b984871?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxjYXN1YWwlMjB3ZWFyJTIwZmFzaGlvbnxlbnwxfHx8fDE3NjUxNzM0OTR8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral'
  },
  {
    id: 5,
    title: 'Haute Couture Masterpiece',
    category: 'Haute Couture',
    designer: 'Isabella Rossi',
    likes: 5234,
    image: 'https://images.unsplash.com/photo-1599674343995-a06e6e50ebad?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxoYXV0ZSUyMGNvdXR1cmUlMjBmYXNoaW9ufGVufDF8fHx8MTc2NTE2MzQ2M3ww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral'
  },
  {
    id: 6,
    title: 'Summer Collection 2024',
    category: 'Summer Collection',
    designer: 'Alex Park',
    likes: 3891,
    image: 'https://images.unsplash.com/photo-1714046298190-7c33737ddc94?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxzdW1tZXIlMjBmYXNoaW9uJTIwY29sbGVjdGlvbnxlbnwxfHx8fDE3NjUxNzM0OTR8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral'
  },
  {
    id: 7,
    title: 'Bohemian Dreams',
    category: 'Bohemian',
    designer: 'Luna Martinez',
    likes: 2654,
    image: 'https://images.unsplash.com/photo-1510678960173-b52e15cbcfb4?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxib2hlbWlhbiUyMGZhc2hpb24lMjBzdHlsZXxlbnwxfHx8fDE3NjUxODQwMjl8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral'
  },
  {
    id: 8,
    title: 'Minimalist Chic',
    category: 'Casual Wear',
    designer: 'Oliver Kim',
    likes: 3287,
    image: 'https://images.unsplash.com/photo-1504198458649-3128b932f49e?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxtaW5pbWFsaXN0JTIwZmFzaGlvbiUyMG91dGZpdHxlbnwxfHx8fDE3NjUyMjU2NDF8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral'
  },
  {
    id: 9,
    title: 'Vintage Revival',
    category: 'Vintage',
    designer: 'Sophia Anderson',
    likes: 2198,
    image: 'https://images.unsplash.com/photo-1476937361516-2eb8cd9b0fa7?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHx2aW50YWdlJTIwZmFzaGlvbiUyMGxvb2t8ZW58MXx8fHwxNzY1MjczNDc0fDA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral'
  },
  {
    id: 10,
    title: 'Active Performance',
    category: 'Athletic Wear',
    designer: 'Ryan Mitchell',
    likes: 4567,
    image: 'https://images.unsplash.com/photo-1758745369561-e963bc5202fe?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxhdGhsZXRpYyUyMHdlYXIlMjBmYXNoaW9ufGVufDF8fHx8MTc2NTI2OTQ1OXww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral'
  },
  {
    id: 11,
    title: 'Winter Elegance',
    category: 'Winter Styles',
    designer: 'Nina Petrova',
    likes: 3142,
    image: 'https://images.unsplash.com/photo-1645606491757-bac7cd8e55b3?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHx3aW50ZXIlMjBjb2F0JTIwZmFzaGlvbnxlbnwxfHx8fDE3NjUyMTE0Mjd8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral'
  },
  {
    id: 12,
    title: 'Party Glam',
    category: 'Evening Wear',
    designer: 'Victoria Santos',
    likes: 5891,
    image: 'https://images.unsplash.com/photo-1754490899906-f793281ea1df?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxwYXJ0eSUyMGRyZXNzJTIwb3V0Zml0fGVufDF8fHx8MTc2NTIxMjM1OHww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral'
  }
];

export function ExplorePage() {
  const [selectedCategory, setSelectedCategory] = useState('All Designs');
  const [searchQuery, setSearchQuery] = useState('');

  const filteredDesigns = designs.filter(design => {
    const matchesCategory = selectedCategory === 'All Designs' || design.category === selectedCategory;
    const matchesSearch = design.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
                         design.designer.toLowerCase().includes(searchQuery.toLowerCase());
    return matchesCategory && matchesSearch;
  });

  return (
    <BackgroundWrapper>
      <main className="max-w-7xl mx-auto px-8 py-16">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-6xl mb-6 text-gray-900">
            Explore Designs
          </h1>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            Discover amazing fashion designs created by our community of talented designers
          </p>
        </div>

        {/* Search and Filter */}
        <div className="mb-12">
          <div className="flex items-center gap-4 mb-8">
            {/* Search Bar */}
            <div className="flex-1 relative">
              <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
              <input
                type="text"
                placeholder="Search designs, designers..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="w-full pl-12 pr-4 py-3 border border-gray-300 rounded-full focus:outline-none focus:ring-2 focus:ring-purple-500 focus:border-transparent"
              />
            </div>
            
            {/* Filter Button */}
            <button className="flex items-center gap-2 px-6 py-3 border border-gray-300 rounded-full hover:bg-gray-50 transition-colors">
              <Filter className="w-5 h-5 text-gray-600" />
              <span className="text-gray-700">Filters</span>
            </button>
          </div>

          {/* Category Tabs */}
          <div className="flex items-center gap-3 overflow-x-auto pb-2">
            {categories.map((category) => (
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

        {/* Trending Section */}
        <div className="mb-12">
          <div className="flex items-center gap-3 mb-6">
            <TrendingUp className="w-6 h-6 text-purple-600" />
            <h2 className="text-3xl text-gray-900">Trending This Week</h2>
          </div>
          <div className="bg-gradient-to-r from-purple-100 to-pink-100 rounded-2xl p-6">
            <div className="grid grid-cols-3 gap-6">
              <div className="bg-white rounded-xl p-4">
                <div className="text-purple-600 mb-2">#1 Trending</div>
                <div className="text-gray-900">Minimalist Elegance</div>
              </div>
              <div className="bg-white rounded-xl p-4">
                <div className="text-pink-600 mb-2">#2 Trending</div>
                <div className="text-gray-900">Bold Patterns</div>
              </div>
              <div className="bg-white rounded-xl p-4">
                <div className="text-blue-600 mb-2">#3 Trending</div>
                <div className="text-gray-900">Sustainable Fashion</div>
              </div>
            </div>
          </div>
        </div>

        {/* Design Grid */}
        <div className="grid grid-cols-3 gap-8">
          {filteredDesigns.map((design) => (
            <div
              key={design.id}
              className="group cursor-pointer bg-white rounded-2xl overflow-hidden shadow-md hover:shadow-2xl transition-shadow"
            >
              <div className="relative h-80 overflow-hidden">
                <ImageWithFallback
                  src={design.image}
                  alt={design.title}
                  className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-300"
                />
                <div className="absolute top-4 right-4 bg-white px-3 py-1 rounded-full text-sm">
                  {design.category}
                </div>
              </div>
              <div className="p-6">
                <h3 className="text-xl mb-2 text-gray-900">{design.title}</h3>
                <div className="flex items-center justify-between">
                  <span className="text-gray-600">by {design.designer}</span>
                  <div className="flex items-center gap-2 text-gray-500">
                    <svg
                      className="w-5 h-5 fill-current text-red-500"
                      viewBox="0 0 24 24"
                    >
                      <path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z" />
                    </svg>
                    <span>{design.likes.toLocaleString()}</span>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Load More */}
        <div className="text-center mt-16">
          <button className="bg-gray-900 text-white px-10 py-4 rounded-full hover:bg-gray-800 transition-colors">
            Load More Designs
          </button>
        </div>
      </main>
    </BackgroundWrapper>
  );
}