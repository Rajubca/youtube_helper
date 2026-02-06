import Link from 'next/link';
import { FaYoutube } from 'react-icons/fa';

export default function Home() {
  return (
    <div className="flex flex-col items-center justify-center min-h-screen py-2 bg-gray-900 text-white">
      <main className="flex flex-col items-center justify-center w-full flex-1 px-20 text-center">
        <h1 className="text-6xl font-bold">
          Welcome to <span className="text-red-600">VidIQ Clone</span>
        </h1>

        <p className="mt-3 text-2xl">
          Supercharge your YouTube channel with data-driven insights.
        </p>

        <div className="mt-8">
          <Link
            href="http://localhost:8000/accounts/google/login/"
            className="flex items-center px-8 py-3 bg-red-600 hover:bg-red-700 text-white font-bold rounded-lg transition-colors text-xl"
          >
            <FaYoutube className="mr-3 text-2xl" />
            Connect with YouTube
          </Link>
        </div>

        <div className="mt-12 grid grid-cols-1 md:grid-cols-3 gap-8 w-full max-w-4xl">
            <div className="p-6 border border-gray-700 rounded-xl bg-gray-800">
                <h3 className="text-xl font-bold mb-2">Analytics</h3>
                <p>Deep dive into your channel performance.</p>
            </div>
            <div className="p-6 border border-gray-700 rounded-xl bg-gray-800">
                <h3 className="text-xl font-bold mb-2">SEO Tools</h3>
                <p>Optimize your videos for maximum reach.</p>
            </div>
             <div className="p-6 border border-gray-700 rounded-xl bg-gray-800">
                <h3 className="text-xl font-bold mb-2">Competitors</h3>
                <p>Track what others are doing in your niche.</p>
            </div>
        </div>
      </main>

      <footer className="flex items-center justify-center w-full h-24 border-t border-gray-700">
        <p>Powered by Next.js & Django</p>
      </footer>
    </div>
  );
}
