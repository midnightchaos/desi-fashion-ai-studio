import { Edit, UserPlus, Megaphone } from 'lucide-react';

interface MessagesPageProps {
  onNavigateHome: () => void;
}

export function MessagesPage({ onNavigateHome }: MessagesPageProps) {
  return (
    <div className="h-screen overflow-y-auto px-4 py-6">
      <div className="max-w-2xl mx-auto">
        {/* New message button */}
        <button className="flex items-center gap-4 w-full p-4 mb-4 hover:bg-purple-50 rounded-xl transition-colors group">
          <div className="w-14 h-14 bg-purple-600 rounded-full flex items-center justify-center flex-shrink-0">
            <Edit className="w-6 h-6 text-white" />
          </div>
          <span className="text-xl text-gray-900">New message</span>
        </button>

        {/* Invite friends */}
        <div className="flex items-center gap-4 p-4 mb-12 hover:bg-purple-50 rounded-xl transition-colors cursor-pointer">
          <div className="w-14 h-14 bg-gray-200 rounded-full flex items-center justify-center flex-shrink-0">
            <UserPlus className="w-6 h-6 text-gray-700" />
          </div>
          <div>
            <div className="text-gray-900 mb-1">Invite your friends</div>
            <div className="text-gray-600">Connect to start chatting</div>
          </div>
        </div>

        {/* Empty state illustration */}
        <div className="text-center py-12">
          <div className="w-64 h-64 mx-auto mb-8 bg-gradient-to-br from-purple-100 to-blue-100 rounded-full flex items-center justify-center relative">
            {/* Megaphone illustration */}
            <div className="relative">
              <div className="w-32 h-32 bg-purple-600 rounded-lg transform -rotate-45 flex items-center justify-center">
                <Megaphone className="w-16 h-16 text-white transform rotate-45" />
              </div>
              {/* Decorative elements */}
              <div className="absolute -top-6 -right-6 w-8 h-8 bg-pink-400 rounded transform rotate-45"></div>
              <div className="absolute -bottom-4 -right-4 w-6 h-6 border-4 border-pink-300 rounded-full"></div>
            </div>
          </div>

          <p className="text-gray-700 max-w-md mx-auto leading-relaxed">
            Updates show activity on your Pins and boards and give you tips on topics to explore. They'll be here soon.
          </p>
        </div>
      </div>
    </div>
  );
}