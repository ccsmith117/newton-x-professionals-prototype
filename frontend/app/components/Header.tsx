import { Link } from "react-router";

export function Header() {
  return (
    <header className="bg-gray-900 border-b border-gray-800 sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          {/* Logo */}
          <div className="flex-shrink-0">
            <Link to="/" className="flex items-center">
              <svg
                className="h-8 w-auto"
                viewBox="0 0 180 40"
                fill="none"
                xmlns="http://www.w3.org/2000/svg"
              >
                <text
                  x="0"
                  y="28"
                  fontSize="24"
                  fontWeight="600"
                  fill="#60a5fa"
                  fontFamily="Inter, sans-serif"
                >
                  NewtonX
                </text>
              </svg>
            </Link>
          </div>

          {/* Navigation Menu - Empty for now */}
          <nav className="flex items-center space-x-8">
            {/* Navigation items will go here */}
          </nav>
        </div>
      </div>
    </header>
  );
}

