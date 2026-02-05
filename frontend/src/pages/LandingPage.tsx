
import { Link } from "react-router-dom";

export function LandingPage() {
    return (
        <div className="min-h-screen flex flex-col items-center justify-center bg-[#111111] text-white">
            <h1 className="text-6xl font-bold mb-8">Minicom</h1>
            <div className="flex gap-4">
                <Link to="/customer" className="px-6 py-3 bg-[#0CF2A0] text-black rounded-lg font-bold hover:bg-opacity-90">
                    Customer Portal
                </Link>
                <Link to="/admin" className="px-6 py-3 bg-gray-700 text-white rounded-lg font-bold hover:bg-opacity-90">
                    Admin Portal
                </Link>
            </div>
        </div>
    );
}
