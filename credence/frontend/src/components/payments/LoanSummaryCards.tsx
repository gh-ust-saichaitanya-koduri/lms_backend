import React from "react";
import { Wallet, TrendingDown, CreditCard, Calendar } from "lucide-react";
import { Loan } from "../../types/repayments";

interface LoanSummaryCardsProps {
  loan: Loan;
}

const formatCurrency = (amount: number): string => {
  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0,
  }).format(amount);
};

export const LoanSummaryCards: React.FC<LoanSummaryCardsProps> = ({ loan }) => {
  const cards = [
    {
      title: "Loan Amount",
      value: formatCurrency(loan.principalAmount),
      icon: Wallet,
    },
    {
      title: "Outstanding",
      value: formatCurrency(loan.outstandingAmount),
      icon: TrendingDown,
    },
    {
      title: "EMI Amount",
      value: formatCurrency(loan.emiAmount),
      icon: CreditCard,
    },
    {
      title: "EMIs Remaining",
      value: loan.remainingEmis != null ? loan.remainingEmis.toString() : "-",
      icon: Calendar,
    },
  ];

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
      {cards.map((card, index) => {
        const Icon = card.icon;
        return (
          <div
            key={index}
            className="bg-white border border-gray-200 rounded-lg p-6 hover:border-indigo-300 transition-colors"
          >
            <div className="flex items-start justify-between mb-3">
              <p className="text-sm font-medium text-gray-600">{card.title}</p>
              <Icon className="w-4 h-4 text-gray-400" />
            </div>
            <p className="text-2xl font-semibold text-gray-900">{card.value}</p>
          </div>
        );
      })}
    </div>
  );
};
