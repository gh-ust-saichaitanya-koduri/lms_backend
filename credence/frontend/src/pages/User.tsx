import React, { useState } from "react";
import {
  LayoutDashboard,
  FileText,
  Wallet,
  CreditCard,
  FolderOpen,
  HelpCircle,
} from "lucide-react";
import Dashboard from "../components/user/Dashboard";
import ApplyForLoan from "../components/user/ApplyForLoan";
import MyLoans from "../components/user/MyLoans";
import Repayments from "../components/user/RepaymentsSection";
import Documents from "../components/user/Documents";
import Support from "../components/user/Support";

interface NavItem {
  id: string;
  name: string;
  icon: React.ReactNode;
  component: React.ReactNode;
}

const User = () => {
  const [activeSection, setActiveSection] = useState("documents");

  const navItems: NavItem[] = [
    {
      id: "dashboard",
      name: "Dashboard",
      icon: <LayoutDashboard className="w-5 h-5" />,
      component: <Dashboard />,
    },
    {
      id: "apply",
      name: "Apply for Loan",
      icon: <FileText className="w-5 h-5" />,
      component: <ApplyForLoan />,
    },
    {
      id: "loans",
      name: "My Loans",
      icon: <Wallet className="w-5 h-5" />,
      component: <MyLoans />,
    },
    {
      id: "repayments",
      name: "Repayments",
      icon: <CreditCard className="w-5 h-5" />,
      component: <Repayments />,
    },
    {
      id: "documents",
      name: "Documents",
      icon: <FolderOpen className="w-5 h-5" />,
      component: <Documents />,
    },
    {
      id: "support",
      name: "Support",
      icon: <HelpCircle className="w-5 h-5" />,
      component: <Support />,
    },
  ];

  const currentSection = navItems.find((item) => item.id === activeSection);

  return (
    <div className="flex h-screen bg-gray-50">
      {/* Sidebar */}
      <aside className="w-64 bg-white border-r border-gray-200 flex flex-col">
        {/* Logo */}
        <div className="p-6 border-b border-gray-200">
          <h1 className="text-2xl font-bold text-gray-900">Credence</h1>
        </div>

        {/* Navigation */}
        <nav className="flex-1 p-4 space-y-1">
          {navItems.map((item) => (
            <button
              key={item.id}
              onClick={() => setActiveSection(item.id)}
              className={`w-full flex items-center cursor-pointer gap-3 px-4 py-3 rounded-lg text-sm font-medium transition-colors ${
                activeSection === item.id
                  ? "bg-blue-50 text-blue-700"
                  : "text-gray-700 hover:bg-gray-50"
              }`}
            >
              {item.icon}
              {item.name}
            </button>
          ))}
        </nav>

        {/* User Info */}
        <div className="p-4 border-t border-gray-200">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-gray-200 rounded-full flex items-center justify-center">
              <span className="text-sm font-medium text-gray-700">RK</span>
            </div>
            <div>
              <p className="text-sm font-medium text-gray-900">Rahul Kumar</p>
              <p className="text-xs text-gray-500">rahul@example.com</p>
              <p className="text-green-800 bg-green-200 w-fit px-2 mt-1.5 rounded-md flex items-center justify-center">user</p>
            </div>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 overflow-y-auto">
        {currentSection?.component}
      </main>
    </div>
  );
};

export default User;
