"use client";

import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { ArrowUp, ArrowDown, Minus, ChevronDown, ChevronUp, Bot } from "lucide-react";
import { cn } from "@/lib/utils";

interface StockCardProps {
    symbol: string;
    price: number;
    change: number;
    changePercent: number;
    volume: number;
    aiScore: number;
    aiVerdict: string;
    aiReason: string;
}

export function StockCard({
    symbol,
    price,
    change,
    changePercent,
    aiScore,
    aiVerdict,
    aiReason,
}: StockCardProps) {
    const [isExpanded, setIsExpanded] = useState(false);

    const isPositive = change >= 0;
    const isStrongBuy = aiScore >= 80;

    // Color logic based on verdict
    const getVerdictColor = (verdict: string) => {
        switch (verdict) {
            case "강력 매수": return "text-green-400 border-green-500/50 bg-green-500/10";
            case "매수": return "text-emerald-400 border-emerald-500/30 bg-emerald-500/10";
            case "매도": return "text-red-400 border-red-500/30 bg-red-500/10";
            case "강력 매도": return "text-rose-500 border-rose-600/50 bg-rose-500/10";
            default: return "text-yellow-400 border-yellow-500/30 bg-yellow-500/10";
        }
    };

    const verdictColorClass = getVerdictColor(aiVerdict);

    return (
        <motion.div
            layout
            className={cn(
                "relative overflow-hidden rounded-xl border bg-slate-900/50 p-4 backdrop-blur-sm transition-all hover:bg-slate-800/50",
                isStrongBuy ? "border-green-500 shadow-[0_0_15px_rgba(34,197,94,0.2)]" : "border-slate-800"
            )}
        >
            <div className="flex items-start justify-between">
                <div className="flex flex-col">
                    <h3 className="text-xl font-bold tracking-tight text-white">{symbol}</h3>
                    <div className="flex items-baseline gap-2 mt-1">
                        <span className="text-2xl font-mono text-white">${price.toFixed(2)}</span>
                        <span
                            className={cn(
                                "flex items-center text-sm font-medium",
                                isPositive ? "text-green-400" : "text-red-400"
                            )}
                        >
                            {isPositive ? <ArrowUp className="w-3 h-3 mr-1" /> : <ArrowDown className="w-3 h-3 mr-1" />}
                            {Math.abs(changePercent).toFixed(2)}%
                        </span>
                    </div>
                </div>

                <div className={cn("px-3 py-1 rounded-full border text-xs font-bold uppercase tracking-wider flex items-center gap-1", verdictColorClass)}>
                    {aiVerdict}
                    <span className="opacity-70 text-[10px]">({aiScore})</span>
                </div>
            </div>

            <div className="mt-4">
                <button
                    onClick={() => setIsExpanded(!isExpanded)}
                    className="flex items-center gap-2 text-xs font-medium text-slate-400 hover:text-white transition-colors"
                >
                    <Bot className="w-4 h-4 text-purple-400" />
                    AI 판단 근거 보기
                    {isExpanded ? <ChevronUp className="w-3 h-3" /> : <ChevronDown className="w-3 h-3" />}
                </button>

                <AnimatePresence>
                    {isExpanded && (
                        <motion.div
                            initial={{ height: 0, opacity: 0 }}
                            animate={{ height: "auto", opacity: 1 }}
                            exit={{ height: 0, opacity: 0 }}
                            className="overflow-hidden"
                        >
                            <div className="pt-3 pb-1">
                                <div className="rounded-lg bg-slate-800/80 p-3 border border-slate-700/50">
                                    <div className="flex gap-2">
                                        <Bot className="w-5 h-5 text-purple-400 flex-shrink-0 mt-0.5" />
                                        <p className="text-sm text-slate-200 leading-relaxed font-light">
                                            {aiReason}
                                        </p>
                                    </div>
                                </div>
                            </div>
                        </motion.div>
                    )}
                </AnimatePresence>
            </div>
        </motion.div>
    );
}
