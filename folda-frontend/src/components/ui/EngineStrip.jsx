import React from "react";
import { Brain, Network, Recycle, Route } from "lucide-react";
import { FOLDA_ENGINES } from "../../constants/foldaEngines";

const ICONS = {
  resourceIq: Brain,
  upura: Recycle,
  knode: Network,
  vecta: Route,
};

export default function EngineStrip() {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-3">
      {FOLDA_ENGINES.map((engine) => {
        const Icon = ICONS[engine.id] || Brain;
        return (
          <div key={engine.id} className="bg-white border border-[#D1E7DD] rounded-lg p-4">
            <div className="flex items-center gap-2 mb-2">
              <div className="w-8 h-8 rounded-lg bg-[#E8F5E9] flex items-center justify-center text-[#2E5C47]">
                <Icon className="w-4 h-4" />
              </div>
              <div>
                <p className="text-sm font-semibold text-gray-900">{engine.name}</p>
                <p className="text-[11px] text-[#2E5C47] font-medium">{engine.label}</p>
              </div>
            </div>
            <p className="text-xs text-gray-500 leading-relaxed">{engine.description}</p>
          </div>
        );
      })}
    </div>
  );
}
