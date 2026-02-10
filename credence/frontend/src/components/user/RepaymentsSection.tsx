import { Repayments } from "../payments/Repayments";

const RepaymentsSection = () => {
  return (
    <div className="p-6">
      {/* <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-8 text-center">
        <h1 className="text-2xl font-semibold text-gray-900 mb-2">
          Repayments
        </h1>
        <p className="text-gray-600">
          Track your payment history, upcoming EMIs, and make payments online
        </p>
      </div> */}
     <Repayments/>
    </div>
  );
};

export default RepaymentsSection;
