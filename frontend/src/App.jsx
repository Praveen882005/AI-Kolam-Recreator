import React, { useState } from "react";
import Home from "./pages/Home";
import Generator from "./pages/Generator";

/**
 * Main App Component
 * Navigation and page management
 */
function App() {
  const [currentPage, setCurrentPage] = useState("home");

  return (
    <div className="min-h-screen">
      {/* Navigation Bar */}
      <nav className="bg-white shadow-md sticky top-0 z-50">
        <div className="max-w-6xl mx-auto px-4 py-4 flex items-center justify-between">
          <div className="text-2xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-purple-600">
            🎨 Kolam AI
          </div>
          <div className="flex gap-4">
            <button
              onClick={() => setCurrentPage("home")}
              className={`px-4 py-2 rounded font-medium transition ${
                currentPage === "home"
                  ? "bg-blue-600 text-white"
                  : "bg-gray-100 text-gray-700 hover:bg-gray-200"
              }`}
            >
              Home
            </button>
            <button
              onClick={() => setCurrentPage("generator")}
              className={`px-4 py-2 rounded font-medium transition ${
                currentPage === "generator"
                  ? "bg-blue-600 text-white"
                  : "bg-gray-100 text-gray-700 hover:bg-gray-200"
              }`}
            >
              Generator
            </button>
          </div>
        </div>
      </nav>

      {/* Page Content */}
      <main>
        {currentPage === "home" && <Home />}
        {currentPage === "generator" && <Generator />}
      </main>

      {/* Footer */}
      <footer className="bg-gray-800 text-white py-6 mt-12">
        <div className="max-w-6xl mx-auto px-4 text-center">
          <p>
            © 2024 Kolam AI Generator | Celebrating Traditional Tamil Art with
            AI
          </p>
          <p className="text-sm text-gray-400 mt-2">
            Built with React, Python, and Computer Vision
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;
