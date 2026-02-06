"use client";

import { useEffect, useState } from "react";
import axios from "axios";
import { StockCard } from "./components/StockCard";
import { RefreshCw } from "lucide-react";

interface Stock {
  symbol: string;
  price: number;
  change: number;
  change_percent: number;
  volume: number;
  ai_score: number;
  ai_verdict: string;
  ai_reason: string;
}

interface Rankings {
  us_stocks: Stock[];
  us_etfs: Stock[];
  kr_stocks: Stock[];
}

export default function Home() {
  const [rankings, setRankings] = useState<Rankings | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchRankings = async () => {
    setLoading(true);
    try {
      // Use environment variable for API URL, fallback to localhost for safety
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
      const res = await axios.get(`${apiUrl}/api/rankings`);
      setRankings(res.data);
      setError("");
    } catch (err) {
      console.error(err);
      setError("Failed to fetch data. Ensure backend is running.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchRankings();
  }, []);

  return (
    <main className="min-h-screen bg-black text-white p-4 md:p-8">
      <div className="max-w-7xl mx-auto space-y-8">
        {/* Header */}
        <header className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-white/10 pb-6">
          <div>
            <h1 className="text-3xl font-extrabold bg-gradient-to-r from-white to-slate-500 bg-clip-text text-transparent">
              주식 판단 AI
            </h1>
            <p className="text-slate-400 text-sm mt-1">
              실시간 분석 & 투자 추천
            </p>
          </div>
          <button
            onClick={fetchRankings}
            disabled={loading}
            className="flex items-center justify-center gap-2 px-4 py-2 bg-white/10 hover:bg-white/20 rounded-lg text-sm font-medium transition-colors disabled:opacity-50"
          >
            <RefreshCw className={`w-4 h-4 ${loading ? "animate-spin" : ""}`} />
            분석 새로고침
          </button>
        </header>

        {error && (
          <div className="bg-red-500/20 border border-red-500/50 text-red-200 p-4 rounded-lg">
            {error}
          </div>
        )}

        {loading && !rankings ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 animate-pulse">
            {[...Array(6)].map((_, i) => (
              <div key={i} className="h-40 bg-slate-800/50 rounded-xl" />
            ))}
          </div>
        ) : rankings ? (
          <div className="space-y-12">
            {/* US Stocks Section */}
            <section>
              <div className="flex items-center gap-3 mb-4">
                <h2 className="text-xl font-bold text-white">🇺🇸 미국 대형주 (Top Picks)</h2>
                <span className="text-xs px-2 py-0.5 bg-blue-500/20 text-blue-300 rounded-full border border-blue-500/30">Wall St.</span>
              </div>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {rankings.us_stocks.map((stock) => (
                  <StockCard
                    key={stock.symbol}
                    symbol={stock.symbol}
                    price={stock.price}
                    change={stock.change}
                    changePercent={stock.change_percent}
                    volume={stock.volume}
                    aiScore={stock.ai_score}
                    aiVerdict={stock.ai_verdict}
                    aiReason={stock.ai_reason}
                  />
                ))}
              </div>
            </section>

            {/* US ETFs Section */}
            <section>
              <div className="flex items-center gap-3 mb-4">
                <h2 className="text-xl font-bold text-white">⚡ 미국 ETF (레버리지/인버스)</h2>
                <span className="text-xs px-2 py-0.5 bg-purple-500/20 text-purple-300 rounded-full border border-purple-500/30">고변동성</span>
              </div>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {rankings.us_etfs.map((stock) => (
                  <StockCard
                    key={stock.symbol}
                    symbol={stock.symbol}
                    price={stock.price}
                    change={stock.change}
                    changePercent={stock.change_percent}
                    volume={stock.volume}
                    aiScore={stock.ai_score}
                    aiVerdict={stock.ai_verdict}
                    aiReason={stock.ai_reason}
                  />
                ))}
              </div>
            </section>

            {/* KR Stocks Section */}
            <section>
              <div className="flex items-center gap-3 mb-4">
                <h2 className="text-xl font-bold text-white">🇰🇷 국내 추천주 (KOSPI)</h2>
                <span className="text-xs px-2 py-0.5 bg-red-500/20 text-red-300 rounded-full border border-red-500/30">KOSPI</span>
              </div>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {rankings.kr_stocks.map((stock) => (
                  <StockCard
                    key={stock.symbol}
                    symbol={stock.symbol}
                    price={stock.price}
                    change={stock.change}
                    changePercent={stock.change_percent}
                    volume={stock.volume}
                    aiScore={stock.ai_score}
                    aiVerdict={stock.ai_verdict}
                    aiReason={stock.ai_reason}
                  />
                ))}
              </div>
            </section>
          </div>
        ) : null}
      </div>
    </main>
  );
}
