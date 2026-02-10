import React, { useState, useEffect } from "react";
import { ChevronDown, Loader2, AlertCircle } from "lucide-react";
import { repaymentApi } from "../../services/repaymentsApi";
import {
  Loan,
  EmiScheduleItem,
  PaymentHistory,
  RazorpaySuccessResponse,
} from "../../types/repayments";
import { LoanSummaryCards } from "./LoanSummaryCards";
import { NextEmiCard } from "./NextEmiCard";
import { EmiScheduleTable } from "./EmiScheduleTable";
import { PaymentHistoryTable } from "./PaymentHistoryTable";

// Razorpay declaration
declare global {
  interface Window {
    Razorpay: any;
  }
}

const formatCurrency = (amount: number): string => {
  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0,
  }).format(amount);
};

export const Repayments: React.FC = () => {
  const [loans, setLoans] = useState<Loan[]>([]);
  const [selectedLoan, setSelectedLoan] = useState<Loan | null>(null);
  const [emiSchedule, setEmiSchedule] = useState<EmiScheduleItem[]>([]);
  const [paymentHistory, setPaymentHistory] = useState<PaymentHistory[]>([]);
  const [loading, setLoading] = useState(true);
  const [processingPayment, setProcessingPayment] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [razorpayLoaded, setRazorpayLoaded] = useState(false);

  // Load Razorpay script
  useEffect(() => {
    const script = document.createElement("script");
    script.src = "https://checkout.razorpay.com/v1/checkout.js";
    script.async = true;
    script.onload = () => setRazorpayLoaded(true);
    document.body.appendChild(script);

    return () => {
      document.body.removeChild(script);
    };
  }, []);

  // Fetch loans on mount
  useEffect(() => {
    fetchLoans();
  }, []);

  // Fetch loan data when selected loan changes
  useEffect(() => {
    if (selectedLoan) {
      fetchLoanData(selectedLoan.id);
    }
  }, [selectedLoan]);

  const fetchLoans = async () => {
    try {
      setLoading(true);
      const data = await repaymentApi.getUserLoans();
      setLoans(data);
      if (data.length > 0) {
        setSelectedLoan(data[0]);
      }
    } catch (err: any) {
      setError(err.message || "Failed to fetch loans");
    } finally {
      setLoading(false);
    }
  };

  const fetchLoanData = async (loanId: string) => {
    try {
      const [loan, schedule, history] = await Promise.all([
        repaymentApi.getLoanById(loanId),
        repaymentApi.getEmiSchedule(loanId),
        repaymentApi.getPaymentHistory(loanId),
      ]);
      setSelectedLoan(loan);
      setEmiSchedule(schedule);
      setPaymentHistory(history);
      setError(null);
    } catch (err: any) {
      setError(err.message || "Failed to fetch loan data");
    }
  };

  const handlePayNow = async () => {
    if (!selectedLoan || !nextEmi || processingPayment || !razorpayLoaded) {
      if (!razorpayLoaded) {
        alert("Payment gateway is loading. Please try again.");
      }
      return;
    }

    try {
      setProcessingPayment(true);

      // Create order
      const orderData = await repaymentApi.createPaymentOrder(
        selectedLoan.id,
        nextEmi.emiAmount,
      );

      // Initialize Razorpay
      const options = {
        key: orderData.key,
        amount: orderData.amount * 100,
        currency: orderData.currency,
        name: "Loan Management System",
        description: `EMI Payment - ${selectedLoan.loanNumber}`,
        order_id: orderData.orderId,
        handler: async (response: RazorpaySuccessResponse) => {
          try {
            await repaymentApi.verifyPayment({
              razorpay_order_id: response.razorpay_order_id,
              razorpay_payment_id: response.razorpay_payment_id,
              razorpay_signature: response.razorpay_signature,
              loanId: selectedLoan.id,
              amount: nextEmi.emiAmount,
            });
            alert("Payment successful!");
            fetchLoanData(selectedLoan.id);
          } catch (err) {
            alert("Payment verification failed");
          } finally {
            setProcessingPayment(false);
          }
        },
        prefill: {
          name: "",
          email: "",
          contact: "",
        },
        theme: {
          color: "#4F46E5",
        },
        modal: {
          ondismiss: () => {
            setProcessingPayment(false);
          },
        },
      };

      const razorpayInstance = new window.Razorpay(options);
      razorpayInstance.open();
    } catch (err: any) {
      alert("Failed to initiate payment: " + err.message);
      setProcessingPayment(false);
    }
  };

  const handleDownloadSchedule = () => {
    alert("Download schedule functionality to be implemented");
  };

  if (loading) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-gray-50">
        <div className="text-center">
          <Loader2 className="mx-auto h-8 w-8 animate-spin text-indigo-600" />
          <p className="mt-2 text-sm text-gray-600">Loading...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-gray-50 px-4">
        <div className="w-full max-w-md rounded-lg border border-red-200 bg-white p-6 shadow-sm">
          <div className="mb-4 flex h-12 w-12 items-center justify-center rounded-full bg-red-100">
            <AlertCircle className="h-6 w-6 text-red-600" />
          </div>
          <h3 className="mb-2 text-lg font-semibold text-gray-900">Error</h3>
          <p className="mb-4 text-sm text-gray-600">{error}</p>
          <button
            onClick={() => window.location.reload()}
            className="inline-flex w-full justify-center rounded-md bg-indigo-600 px-3 py-2 text-sm font-semibold text-white shadow-sm hover:bg-indigo-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-indigo-600"
          >
            Try Again
          </button>
        </div>
      </div>
    );
  }

  if (!selectedLoan) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-gray-50">
        <p className="text-sm text-gray-600">No loans found</p>
      </div>
    );
  }

  const nextEmi = emiSchedule.find(
    (emi) => emi.status === "upcoming" || emi.status === "pending",
  );

  return (
    <div className="min-h-screen bg-gray-50 py-8 px-4 sm:px-6 lg:px-8">
      <div className="mx-auto max-w-7xl">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold tracking-tight text-gray-900">
            Repayment Schedule
          </h1>
          <p className="mt-2 text-sm text-gray-600">
            View EMI schedule and payment history
          </p>
        </div>

        {/* Loan Selector */}
        <div className="mb-6">
          <label
            htmlFor="loan-select"
            className="block text-sm font-medium text-gray-700 mb-2"
          >
            Select Loan
          </label>
          <div className="relative">
            <select
              id="loan-select"
              value={selectedLoan.id}
              onChange={(e) => {
                const loan = loans.find((l) => l.id === e.target.value);
                if (loan) setSelectedLoan(loan);
              }}
              className="block w-full rounded-md border-gray-300 py-2 pl-3 pr-10 text-base focus:border-indigo-500 focus:outline-none focus:ring-indigo-500 sm:text-sm bg-white border shadow-sm"
            >
              {loans.map((loan) => (
                <option key={loan.id} value={loan.id}>
                  {loan.loanNumber} - {loan.loanType} (Outstanding:{" "}
                  {formatCurrency(loan.outstandingAmount)})
                </option>
              ))}
            </select>
           
          </div>
        </div>

        {/* Summary Cards */}
        <LoanSummaryCards loan={selectedLoan} />

        {/* Next Payment Due */}
        <NextEmiCard
          nextEmi={nextEmi || null}
          onPayNow={handlePayNow}
          loading={processingPayment}
        />

        {/* EMI Schedule & Payment History */}
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
          <EmiScheduleTable
            schedule={emiSchedule}
            onDownload={handleDownloadSchedule}
          />
          <PaymentHistoryTable history={paymentHistory} />
        </div>
      </div>
    </div>
  );
};
