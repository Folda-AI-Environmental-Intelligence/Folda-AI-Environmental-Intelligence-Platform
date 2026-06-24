/* eslint-disable react-refresh/only-export-components */
import React, { createContext, useMemo, useState } from "react";

export const LanguageContext = createContext(null);

const STORAGE_KEY = "foldaLanguage";

export const translations = {
  en: {
    appName: "Folda",
    fullName: "Folda AI Environmental Intelligence Platform",
    tagline: "The earth, land, and resource intelligence folder for SMEs",
    shortTagline: "Classify. Connect. Recover. Report.",
    onboardingTitle: "Welcome to Folda",
    onboardingSubtitle:
      "Turn SME waste, byproducts, and sourcing data into reusable value and SDG 15 impact.",
    chooseRole: "Please choose what best describes you to get started.",
    businessOwner: "SME / Business owner",
    businessDescription: "Hospitality, agro-processing, retail, fashion, woodwork",
    businessDetails:
      "Use ReSourceIQ to classify materials, estimate value, find reuse partners, request pickup through Vecta, and track impact.",
    partner: "Recovery partner",
    partnerDescription: "Collectors, recyclers, composters, processors, farmers",
    partnerDetails:
      "Discover resources through Knode, request pickup, connect with SMEs, and use Upura pathways to turn recovered materials into value.",
    admin: "Admin",
    adminDescription: "Program and platform operations",
    adminDetails:
      "Manage users, listings, pickup activity, impact metrics, and ecosystem performance across Folda.",
    signUp: "Sign Up",
    signIn: "Sign In",
    alreadyHaveAccount: "Already have an account?",
    loginBrandLine: "AI-powered environmental intelligence for SMEs.",
    dashboard: "Dashboard",
    resourceListings: "Resource Listings",
    classifyMaterial: "Classify Material",
    requestPickup: "Request Pickup",
    notifications: "Notifications",
    history: "History",
    settings: "Settings",
    logout: "Logout",
    profile: "Profile",
    language: "Language",
    languageSettings: "Language Settings",
    preferredLanguage: "Preferred language",
    english: "English",
    pidgin: "Pidgin",
    languageHelper:
      "Choose the language style Folda should use for core navigation and onboarding.",
    saveChanges: "Save Changes",
    modulesTitle: "Platform engines",
    resourceIq: "ReSourceIQ",
    resourceIqDesc: "AI classification, suggestion, and value recommendation engine.",
    upura: "Upura",
    upuraDesc: "Circular economy engine for reuse pathways and landfill diversion.",
    knode: "Knode",
    knodeDesc: "Network and data layer for SMEs, partners, pickups, and impact data.",
    vecta: "Vecta",
    vectaDesc: "Operations bridge for pickup coordination, matching, logistics, and chat.",
  },
  pcm: {
    appName: "Folda",
    fullName: "Folda AI Environmental Intelligence Platform",
    tagline: "Earth, land, and resource sense for SMEs",
    shortTagline: "Check am. Connect. Recover. Show impact.",
    onboardingTitle: "Welcome to Folda",
    onboardingSubtitle:
      "Turn business waste, byproduct, and sourcing info into value and SDG 15 impact.",
    chooseRole: "Choose the one wey describe you well.",
    businessOwner: "SME / Business owner",
    businessDescription: "Hotel, food processing, shop, fashion, woodwork",
    businessDetails:
      "Use ReSourceIQ check wetin material be, see how much e fit worth, find who fit use am, ask Vecta for pickup, and see your impact.",
    partner: "Recovery partner",
    partnerDescription: "Collectors, recyclers, composters, processors, farmers",
    partnerDetails:
      "Find materials through Knode, ask for pickup, connect with SMEs, and use Upura pathways make recovered things become value.",
    admin: "Admin",
    adminDescription: "People wey dey manage the platform",
    adminDetails:
      "Manage users, listings, pickups, impact numbers, and how Folda ecosystem dey perform.",
    signUp: "Sign Up",
    signIn: "Sign In",
    alreadyHaveAccount: "You get account already?",
    loginBrandLine: "AI environmental sense for SMEs.",
    dashboard: "Dashboard",
    resourceListings: "Resource Listings",
    classifyMaterial: "Check Material",
    requestPickup: "Ask For Pickup",
    notifications: "Notifications",
    history: "History",
    settings: "Settings",
    logout: "Logout",
    profile: "Profile",
    language: "Language",
    languageSettings: "Language Settings",
    preferredLanguage: "Language wey you prefer",
    english: "English",
    pidgin: "Pidgin",
    languageHelper:
      "Choose the language Folda go use for main menu and onboarding.",
    saveChanges: "Save Changes",
    modulesTitle: "Platform engines",
    resourceIq: "ReSourceIQ",
    resourceIqDesc: "AI engine wey classify, suggest, and estimate material value.",
    upura: "Upura",
    upuraDesc: "Circular economy engine for reuse path and landfill reduction.",
    knode: "Knode",
    knodeDesc: "Network and data layer for SMEs, partners, pickups, and impact data.",
    vecta: "Vecta",
    vectaDesc: "Operations bridge for pickup, matching, logistics, and chat.",
  },
};

export function LanguageProvider({ children }) {
  const [language, setLanguageState] = useState(() => {
    if (typeof window === "undefined") return "en";
    return localStorage.getItem(STORAGE_KEY) || "en";
  });

  const setLanguage = (nextLanguage) => {
    const safeLanguage = translations[nextLanguage] ? nextLanguage : "en";
    setLanguageState(safeLanguage);
    localStorage.setItem(STORAGE_KEY, safeLanguage);
  };

  const value = useMemo(
    () => ({
      language,
      setLanguage,
      t: translations[language] || translations.en,
    }),
    [language],
  );

  return (
    <LanguageContext.Provider value={value}>
      {children}
    </LanguageContext.Provider>
  );
}
