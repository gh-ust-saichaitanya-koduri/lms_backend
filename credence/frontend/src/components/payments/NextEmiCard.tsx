import React from "react";
import { Calendar, Clock, AlertCircle, CheckCircle2 } from "lucide-react";
import { EmiScheduleItem } from "../../types/repayments";

interface NextEmiCardProps {
  nextEmi: EmiScheduleItem | null;
  onPayNow: () => void;
  loading?: boolean;
}

const formatCurrency = (amount: number): string => {
  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0,
  }).format(amount);
};

const calculateDaysRemaining = (dueDate: string): number => {
  const today = new Date();
  const due = new Date(dueDate);
  const diffTime = due.getTime() - today.getTime();
  const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));
  return diffDays;
};

export const NextEmiCard: React.FC<NextEmiCardProps> = ({
  nextEmi,
  onPayNow,
  loading = false,
}) => {
  if (!nextEmi) {
    return (
      <div className="bg-white border border-gray-200 rounded-lg p-6 mb-6">
        <div className="flex items-center gap-3">
          <div className="h-10 w-10 rounded-lg bg-green-100 flex items-center justify-center">
            <CheckCircle2 className="w-5 h-5 text-green-600" />
          </div>
          <div>
            <h3 className="text-base font-semibold text-gray-900">
              All Caught Up!
            </h3>
            <p className="text-sm text-gray-500">No upcoming payments</p>
          </div>
        </div>
      </div>
    );
  }

  const daysRemaining = calculateDaysRemaining(nextEmi.dueDate);
  const isOverdue = daysRemaining < 0;
  const isDueToday = daysRemaining === 0;

  return (
    <div className="bg-indigo-600 text-white rounded-lg p-6 mb-6">
      <div className="flex items-center justify-between">
        <div className="flex-1">
          <div className="flex items-center gap-2 mb-2">
            <Calendar className="w-4 h-4" />
            <h3 className="text-sm font-medium">Next Payment Due</h3>
          </div>
          <p className="text-3xl font-bold mb-3">
            {formatCurrency(nextEmi.emiAmount)}
          </p>
          <p className="text-sm text-indigo-100">
            Due on{" "}
            {new Date(nextEmi.dueDate).toLocaleDateString("en-IN", {
              day: "2-digit",
              month: "short",
              year: "numeric",
            })}{" "}
            (
            {isOverdue
              ? `${Math.abs(daysRemaining)} days overdue`
              : isDueToday
                ? "Due today"
                : `${daysRemaining} days remaining`}
            )
          </p>
        </div>
        <button
          onClick={onPayNow}
          disabled={loading}
          className="ml-4 inline-flex items-center justify-center rounded-md bg-white px-6 py-2.5 text-sm font-semibold text-indigo-600 shadow-sm hover:bg-indigo-50 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-white disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
        >
          {loading ? "Processing..." : "Pay Now"}
        </button>
      </div>
    </div>
  );
};
