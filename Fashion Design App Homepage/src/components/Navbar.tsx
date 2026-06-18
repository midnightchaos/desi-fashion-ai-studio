import { Palette } from 'lucide-react';

interface NavbarProps {
  onNavigate: (page: 'home' | 'about' | 'explore' | 'login') => void;
}

export function Navbar({ onNavigate }: NavbarProps) {
  return (
    <nav className="relative z-50 flex items-center justify-between px-8 py-6 bg-white border-b border-gray-200">
      {/* Left side - Logo and Name */}
      <div className="flex items-center gap-3 cursor-pointer" onClick={() => onNavigate('home')}>
        <div className="bg-gradient-to-br from-purple-600 to-pink-600 p-2 rounded-lg">
          <Palette className="w-6 h-6 text-white" />
        </div>
        <span className="text-2xl tracking-tight text-gray-900">desimorph</span>
      </div>

      {/* Right side - Navigation Links */}
      <div className="flex items-center gap-6">
        <button 
          onClick={() => onNavigate('about')}
          className="text-gray-700 hover:text-gray-900 transition-colors"
        >
          About
        </button>
        <button 
          onClick={() => onNavigate('explore')}
          className="text-gray-700 hover:text-gray-900 transition-colors"
        >
          Explore
        </button>
        <button
          onClick={() => onNavigate('login')}
          className="bg-purple-600 text-white px-6 py-2 rounded-full hover:bg-purple-700 transition-colors"
        >
          Log in
        </button>
        <button className="bg-gray-100 text-gray-900 px-6 py-2 rounded-full hover:bg-gray-200 transition-colors">
          Sign up
        </button>
      </div>
    </nav>
  );
}