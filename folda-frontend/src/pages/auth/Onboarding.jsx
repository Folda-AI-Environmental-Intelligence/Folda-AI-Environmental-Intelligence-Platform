import React, { useContext, useState } from "react";
import { useNavigate } from "react-router-dom";
import { Building2, Network, ShieldCheck, Brain, Recycle, Route } from "lucide-react";
import { LanguageContext } from "../../context/LanguageContext";

const Onboarding = () => {
  const navigate = useNavigate();
  const { t } = useContext(LanguageContext);
  const [selectedRole, setSelectedRole] = useState("business");

  const roles = [
    {
      id: "business",
      title: t.businessOwner,
      description: t.businessDescription,
      details: t.businessDetails,
      icon: Building2,
      path: "/signup-business",
    },
    {
      id: "partner",
      title: t.partner,
      description: t.partnerDescription,
      details: t.partnerDetails,
      icon: Network,
      path: "/signup-partner",
    },
    {
      id: "admin",
      title: t.admin,
      description: t.adminDescription,
      details: t.adminDetails,
      icon: ShieldCheck,
      path: "/signup-admin",
    },
  ];

  const engines = [
    { name: t.resourceIq, description: t.resourceIqDesc, icon: Brain },
    { name: t.upura, description: t.upuraDesc, icon: Recycle },
    { name: t.knode, description: t.knodeDesc, icon: Network },
    { name: t.vecta, description: t.vectaDesc, icon: Route },
  ];

  return (
    <div className="min-h-screen bg-white flex flex-col items-center justify-center px-6 py-12">
      <div className="text-center mb-10 max-w-3xl">
        <p className="text-xs font-semibold uppercase tracking-[0.2em] text-[#2E5C47] mb-3">
          {t.fullName}
        </p>
        <h1 className="text-4xl font-bold text-gray-900 mb-3">
          {t.onboardingTitle}
        </h1>
        <p className="text-base text-gray-600">{t.onboardingSubtitle}</p>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 max-w-5xl w-full mb-10">
        {engines.map((engine) => {
          const Icon = engine.icon;
          return (
            <div key={engine.name} className="border border-[#D1E7DD] rounded-lg p-4 bg-[#F5F7F6]">
              <Icon className="w-5 h-5 text-[#2E5C47] mb-2" />
              <h2 className="text-sm font-semibold text-gray-900">{engine.name}</h2>
              <p className="text-xs text-gray-600 mt-1 leading-relaxed">{engine.description}</p>
            </div>
          );
        })}
      </div>

      <p className="text-sm text-gray-700 mb-8">{t.chooseRole}</p>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 max-w-5xl w-full mb-8">
        {roles.map((role) => {
          const Icon = role.icon;
          const isSelected = selectedRole === role.id;

          return (
            <div
              key={role.id}
              onClick={() => setSelectedRole(role.id)}
              className={`relative p-6 rounded-lg border-2 cursor-pointer transition-all duration-200 ${
                isSelected
                  ? "border-[#2E5C47] bg-white shadow-md"
                  : "border-gray-200 bg-white hover:border-gray-300"
              }`}
            >
              <div className="absolute top-4 right-4">
                <div
                  className={`w-5 h-5 rounded-full border-2 flex items-center justify-center ${
                    isSelected ? "border-[#2E5C47]" : "border-gray-300"
                  }`}
                >
                  {isSelected && <div className="w-2.5 h-2.5 rounded-full bg-[#2E5C47]" />}
                </div>
              </div>

              <div className="flex items-center gap-2 mb-2">
                <Icon className={`w-5 h-5 ${isSelected ? "text-[#2E5C47]" : "text-gray-500"}`} />
                <h3 className="font-semibold text-gray-900 text-sm">{role.title}</h3>
              </div>

              <p className="text-xs text-gray-500 mb-3">{role.description}</p>
              <p className="text-xs text-gray-600 leading-relaxed mb-6">{role.details}</p>

              <button
                onClick={(e) => {
                  e.stopPropagation();
                  navigate(role.path);
                }}
                className="w-full py-2.5 rounded-md text-sm font-medium bg-[#2E5C47] text-white hover:bg-[#234a38] transition-colors"
              >
                {t.signUp}
              </button>
            </div>
          );
        })}
      </div>

      <p className="text-sm text-gray-600">
        {t.alreadyHaveAccount}{" "}
        <button
          onClick={() => navigate("/login")}
          className="text-[#2E5C47] font-medium hover:underline"
        >
          {t.signIn}
        </button>
      </p>
    </div>
  );
};

export default Onboarding;
