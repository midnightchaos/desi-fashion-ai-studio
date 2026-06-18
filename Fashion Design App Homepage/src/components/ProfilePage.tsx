import { useState } from 'react';
import { Share2, Edit, ArrowLeft } from 'lucide-react';

interface ProfilePageProps {
  onNavigateHome: () => void;
}

export function ProfilePage({ onNavigateHome }: ProfilePageProps) {
  const [activeTab, setActiveTab] = useState<'posts' | 'saved'>('posts');
  
  // Mock data - replace with actual user data
  const userName = "Priscilla";
  const followersCount = 0;
  const followingCount = 0;
  const posts: any[] = []; // Empty for now
  const savedItems: any[] = []; // Empty for now

  return (
    <div className="h-screen overflow-y-auto px-4 py-6">
      <div className="max-w-2xl mx-auto">
        {/* Back button */}
        <button 
          onClick={onNavigateHome}
          className="mb-6 p-2 hover:bg-gray-100 rounded-full transition-colors"
        >
          <ArrowLeft className="w-6 h-6 text-gray-600" />
        </button>

        {/* Profile name */}
        <div className="text-center mb-6">
          <h1 className="text-4xl text-gray-900 mb-4">{userName}</h1>
          
          {/* Followers count */}
          <div className="flex items-center justify-center gap-6 mb-6">
            <div className="text-center">
              <div className="text-gray-900">{followersCount}</div>
              <div className="text-sm text-gray-600">followers</div>
            </div>
            <div className="text-center">
              <div className="text-gray-900">{followingCount}</div>
              <div className="text-sm text-gray-600">following</div>
            </div>
          </div>

          {/* Action buttons */}
          <div className="flex items-center justify-center gap-4">
            <button className="flex items-center gap-2 px-6 py-3 bg-gray-100 hover:bg-gray-200 rounded-full transition-colors">
              <Share2 className="w-5 h-5 text-gray-700" />
              <span className="text-gray-900">Share profile</span>
            </button>
            <button className="flex items-center gap-2 px-6 py-3 bg-gray-100 hover:bg-gray-200 rounded-full transition-colors">
              <Edit className="w-5 h-5 text-gray-700" />
              <span className="text-gray-900">Edit profile</span>
            </button>
          </div>
        </div>

        {/* Tabs */}
        <div className="border-b border-gray-200 mb-8">
          <div className="flex justify-center gap-8">
            <button
              onClick={() => setActiveTab('posts')}
              className={`pb-4 relative ${
                activeTab === 'posts' 
                  ? 'text-gray-900' 
                  : 'text-gray-500 hover:text-gray-700'
              }`}
            >
              Posts
              {activeTab === 'posts' && (
                <div className="absolute bottom-0 left-0 right-0 h-0.5 bg-gray-900" />
              )}
            </button>
            <button
              onClick={() => setActiveTab('saved')}
              className={`pb-4 relative ${
                activeTab === 'saved' 
                  ? 'text-gray-900' 
                  : 'text-gray-500 hover:text-gray-700'
              }`}
            >
              Saved
              {activeTab === 'saved' && (
                <div className="absolute bottom-0 left-0 right-0 h-0.5 bg-gray-900" />
              )}
            </button>
          </div>
        </div>

        {/* Content area */}
        {activeTab === 'posts' && (
          <div className="py-12">
            {posts.length === 0 ? (
              <div className="text-center">
                <p className="text-gray-600 text-xl">Post your first</p>
              </div>
            ) : (
              <div className="grid grid-cols-3 gap-4">
                {posts.map((post) => (
                  <div key={post.id} className="aspect-square bg-gray-100 rounded-lg" />
                ))}
              </div>
            )}
          </div>
        )}

        {activeTab === 'saved' && (
          <div className="py-12">
            {savedItems.length === 0 ? (
              <div className="text-center">
                <p className="text-gray-600 text-xl mb-6">You haven't saved any yet</p>
                <button
                  onClick={onNavigateHome}
                  className="px-8 py-3 bg-purple-600 hover:bg-purple-700 text-white rounded-full transition-colors"
                >
                  Find ideas
                </button>
              </div>
            ) : (
              <div className="grid grid-cols-3 gap-4">
                {savedItems.map((item) => (
                  <div key={item.id} className="aspect-square bg-gray-100 rounded-lg" />
                ))}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}