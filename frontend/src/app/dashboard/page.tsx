'use client';
import { useEffect, useState } from 'react';
import axios from 'axios';
import { useRouter } from 'next/navigation';

export default function Dashboard() {
  const [stats, setStats] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const router = useRouter();

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await axios.get('http://localhost:8000/api/youtube/stats/', {
          withCredentials: true,
        });
        setStats(response.data);
      } catch (err: any) {
        console.error(err);
        if (err.response?.status === 403 || err.response?.status === 401) {
             setError("Please log in to view stats.");
        } else {
             setError('Failed to fetch stats. Make sure you connected your channel.');
        }
      } finally {
        setLoading(false);
      }
    };

    fetchStats();
  }, []);

  if (loading) return <div className="min-h-screen flex items-center justify-center bg-gray-900 text-white">Loading...</div>;

  return (
    <div className="min-h-screen bg-gray-900 text-white p-8">
      <h1 className="text-3xl font-bold mb-8">Channel Dashboard</h1>

      {error && (
        <div className="bg-red-600 p-4 rounded mb-4">
            {error}
             <div className="mt-2">
                <a href="http://localhost:8000/accounts/google/login/" className="underline">Connect YouTube Account</a>
             </div>
        </div>
      )}

      {stats && (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
           <div className="bg-gray-800 p-6 rounded-lg border border-gray-700">
              <h3 className="text-gray-400 text-sm font-uppercase">Subscribers</h3>
              <p className="text-3xl font-bold">{stats.subscriberCount ? parseInt(stats.subscriberCount).toLocaleString() : '0'}</p>
           </div>
           <div className="bg-gray-800 p-6 rounded-lg border border-gray-700">
              <h3 className="text-gray-400 text-sm font-uppercase">Total Views</h3>
              <p className="text-3xl font-bold">{stats.viewCount ? parseInt(stats.viewCount).toLocaleString() : '0'}</p>
           </div>
           <div className="bg-gray-800 p-6 rounded-lg border border-gray-700">
              <h3 className="text-gray-400 text-sm font-uppercase">Videos</h3>
              <p className="text-3xl font-bold">{stats.videoCount ? parseInt(stats.videoCount).toLocaleString() : '0'}</p>
           </div>
           <div className="bg-gray-800 p-6 rounded-lg border border-gray-700 flex items-center">
              <img src={stats.thumbnail} alt="Channel" className="w-12 h-12 rounded-full mr-4"/>
              <div>
                  <h3 className="font-bold">{stats.title}</h3>
                  <span className="text-xs text-green-400">Connected</span>
              </div>
           </div>
        </div>
      )}
    </div>
  );
}
