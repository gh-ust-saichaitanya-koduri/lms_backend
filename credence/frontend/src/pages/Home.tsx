import { useState, useEffect } from "react";
import {
  ArrowRight,
  Shield,
  Clock,
  TrendingUp,
  CheckCircle,
  Zap,
  CreditCard,
  Home as HomeIcon,
  Car,
  GraduationCap,
  Briefcase,
  Award,
  Sparkles,
  ArrowUpRight,
  Plus,
  Minus,
  Headphones,
} from "lucide-react";
import { Link } from "react-router-dom";

const Home = () => {
  const [currentLoan, setCurrentLoan] = useState(0);
  const [menuOpen, setMenuOpen] = useState(false);
  const [openFaq, setOpenFaq] = useState<number | null>(null);

  const benefits = [
    "No hidden charges or fees",
    "Competitive interest rates",
    "Flexible repayment options",
    "Digital documentation process",
    "24/7 customer support",
    "Easy EMI calculator",
  ];

  // Loan types for hero rotation
  const heroLoans = [
    {
      icon: <CreditCard className="w-12 h-12" />,
      title: "Personal Loan",
      subtitle: "Quick & Easy",
      amount: "Up to ₹25 Lakhs",
      rate: "10.5% p.a.",
      gradient: "from-indigo-500 to-purple-600",
    },
    {
      icon: <HomeIcon className="w-12 h-12" />,
      title: "Home Loan",
      subtitle: "Your Dream Home",
      amount: "Up to ₹5 Crores",
      rate: "8.5% p.a.",
      gradient: "from-purple-500 to-pink-600",
    },
    {
      icon: <Car className="w-12 h-12" />,
      title: "Car Loan",
      subtitle: "Drive Your Dreams",
      amount: "Up to ₹1 Crore",
      rate: "9.0% p.a.",
      gradient: "from-pink-500 to-rose-600",
    },
    {
      icon: <GraduationCap className="w-12 h-12" />,
      title: "Education Loan",
      subtitle: "Invest in Future",
      amount: "Up to ₹50 Lakhs",
      rate: "9.5% p.a.",
      gradient: "from-blue-500 to-indigo-600",
    },
  ];

  // Auto-rotate loans
  useEffect(() => {
    const timer = setInterval(() => {
      setCurrentLoan((prev) => (prev + 1) % heroLoans.length);
    }, 3000);
    return () => clearInterval(timer);
  }, []);

  const features = [
    {
      icon: <Clock className="w-6 h-6" />,
      title: "Quick Approval",
      description:
        "Get your loan approved in as little as 24 hours with our streamlined process.",
    },
    {
      icon: <Shield className="w-6 h-6" />,
      title: "Secure & Safe",
      description:
        "Bank-level security to protect your personal and financial information.",
    },
    {
      icon: <TrendingUp className="w-6 h-6" />,
      title: "Flexible Terms",
      description:
        "Choose repayment terms that fit your budget and financial goals.",
    },
    {
      icon: <Zap className="w-6 h-6" />,
      title: "Instant Disbursal",
      description:
        "Once approved, funds are transferred directly to your account immediately.",
    },
  ];

  const loanTypes = [
    {
      icon: <CreditCard className="w-10 h-10" />,
      title: "Personal Loan",
      amount: "Up to ₹25 Lakhs",
      rate: "10.5% p.a.",
      tenure: "12-60 months",
      gradient: "from-indigo-500 to-purple-500",
      features: ["Minimal documentation", "Quick disbursal", "Flexible tenure"],
      popular: true,
    },
    {
      icon: <HomeIcon className="w-10 h-10" />,
      title: "Home Loan",
      amount: "Up to ₹5 Crores",
      rate: "8.5% p.a.",
      tenure: "Up to 30 years",
      gradient: "from-purple-500 to-pink-500",
      features: ["Tax benefits", "Balance transfer", "Top-up facility"],
      popular: false,
    },
    {
      icon: <Car className="w-10 h-10" />,
      title: "Car Loan",
      amount: "Up to ₹1 Crore",
      rate: "9.0% p.a.",
      tenure: "12-84 months",
      gradient: "from-pink-500 to-rose-500",
      features: ["Zero down payment", "New & used cars", "Quick approval"],
      popular: false,
    },
    {
      icon: <GraduationCap className="w-10 h-10" />,
      title: "Education Loan",
      amount: "Up to ₹50 Lakhs",
      rate: "9.5% p.a.",
      tenure: "Up to 15 years",
      gradient: "from-blue-500 to-indigo-500",
      features: ["Moratorium period", "100% financing", "Covers all expenses"],
      popular: false,
    },
  ];

  const faqs = [
    {
      question: "What documents are required for a personal loan?",
      answer:
        "You'll need identity proof (Aadhaar/PAN), address proof, income proof (salary slips/bank statements for last 3 months), and passport-size photographs. Self-employed individuals need additional business documents.",
    },
    {
      question: "How quickly can I get my loan approved?",
      answer:
        "Our streamlined digital process ensures approval within 24 hours for most applications. Once approved, funds are typically disbursed within 1-2 business days directly to your bank account.",
    },
    {
      question: "What is the minimum credit score required?",
      answer:
        "While we consider applications with various credit scores, a CIBIL score of 750 or above significantly improves your chances of approval and helps you get better interest rates. However, we evaluate each application holistically.",
    },
    {
      question: "Can I prepay my loan without penalties?",
      answer:
        "Yes, we offer flexible prepayment options. You can make part-prepayments or foreclose your loan entirely without any prepayment charges after 6 months from the date of disbursement.",
    },
    {
      question: "What is the maximum loan tenure available?",
      answer:
        "Loan tenure varies by product: Personal loans up to 5 years, Home loans up to 30 years, Car loans up to 7 years, and Education loans up to 15 years. Choose a tenure that fits your repayment capacity.",
    },
    {
      question: "Are there any hidden charges?",
      answer:
        "We believe in complete transparency. All charges including processing fees, GST, and any other applicable charges are clearly mentioned upfront. There are no hidden costs or surprise fees.",
    },
  ];

  const stats = [
    { value: "50K+", label: "Happy Customers" },
    { value: "₹500Cr+", label: "Loans Disbursed" },
    { value: "98%", label: "Approval Rate" },
    { value: "4.8★", label: "Customer Rating" },
  ];

  return (
    <div className="min-h-screen bg-white">
      <style>
        {`
          @import url("https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap");
          * {
            font-family: "Inter", sans-serif;
          }
        `}
      </style>

      {/* Navbar */}
      <nav className=" sticky top-0 z-50 border-b backdrop-blur-sm border-neutral-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center">
              <h1 className="text-2xl font-bold bg-gradient-to-r from-indigo-600 to-purple-600 bg-clip-text text-transparent">
                Credence
              </h1>
            </div>

            {/* Desktop Menu */}
            <div className="hidden md:flex items-center space-x-8">
              <a
                href="#features"
                className="text-sm font-medium text-neutral-700 hover:text-indigo-600 transition-colors"
              >
                Features
              </a>
              <a
                href="#howitworks"
                className="text-sm font-medium text-neutral-700 hover:text-indigo-600 transition-colors"
              >
                How It works
              </a>
              <a
                href="#loans"
                className="text-sm font-medium text-neutral-700 hover:text-indigo-600 transition-colors"
              >
                Loans
              </a>
              <a
                href="#faq"
                className="text-sm font-medium text-neutral-700 hover:text-indigo-600 transition-colors"
              >
                FAQ
              </a>
              <a
                href="#contact"
                className="text-sm font-medium text-neutral-700 hover:text-indigo-600 transition-colors"
              >
                Contact
              </a>
            </div>

            <div className="flex items-center space-x-4">
              <Link
                to="/login"
                className="text-sm font-medium text-neutral-700 hover:text-indigo-600 transition-colors max-md:hidden"
              >
                Login
              </Link>
              <Link
                to="/signup"
                className="max-md:hidden px-6 py-2.5 bg-indigo-600 hover:bg-indigo-700 active:scale-95 rounded-full text-white text-sm transition-all"
              >
                Get Started
              </Link>

              {/* Mobile Menu Button */}
              <button
                aria-label="menu burger"
                className="md:hidden"
                onClick={() => setMenuOpen(true)}
              >
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  width="24"
                  height="24"
                  viewBox="0 0 24 24"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth="2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                >
                  <path d="M3 12h18M3 18h18M3 6h18" />
                </svg>
              </button>
            </div>
          </div>
        </div>

        {/* Mobile Menu Overlay */}
        {menuOpen && (
          <div className="fixed inset-0 bg-white/95 backdrop-blur-sm z-50 md:hidden flex flex-col items-center justify-center gap-8">
            <a
              className="text-lg text-neutral-800 hover:text-indigo-600"
              href="#features"
              onClick={() => setMenuOpen(false)}
            >
              Features
            </a>
            <a
              className="text-lg text-neutral-800 hover:text-indigo-600"
              href="#loans"
              onClick={() => setMenuOpen(false)}
            >
              Loans
            </a>
            <a
              className="text-lg text-neutral-800 hover:text-indigo-600"
              href="#faq"
              onClick={() => setMenuOpen(false)}
            >
              FAQ
            </a>
            <a
              className="text-lg text-neutral-800 hover:text-indigo-600"
              href="#contact"
              onClick={() => setMenuOpen(false)}
            >
              Contact
            </a>
            <Link
              to="/signup"
              className="px-6 py-2.5 bg-indigo-600 hover:bg-indigo-700 rounded-full text-white text-sm"
              onClick={() => setMenuOpen(false)}
            >
              Get Started
            </Link>
            <button
              aria-label="close menu"
              className="absolute top-6 right-6"
              onClick={() => setMenuOpen(false)}
            >
              <svg
                xmlns="http://www.w3.org/2000/svg"
                width="24"
                height="24"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                strokeWidth="2"
                strokeLinecap="round"
                strokeLinejoin="round"
              >
                <path d="M18 6 6 18M6 6l12 12" />
              </svg>
            </button>
          </div>
        )}
      </nav>

      {/* Hero Section */}
      <section className='w-full bg-[url("https://assets.prebuiltui.com/images/components/hero-section/hero-grid-gradient-img.png")] bg-cover bg-center bg-no-repeat px-4 pb-10'>
        <div className="w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col-reverse lg:flex-row items-center justify-between gap-12 py-20">
          {/* Left Content */}
          <div className="flex flex-col items-start max-w-2xl">
            <a
              href="#"
              className="flex items-center gap-2 bg-indigo-50 border border-indigo-200 rounded-full p-1 pr-3 text-sm mx-auto lg:mx-0"
            >
              <span className="bg-indigo-600 text-white text-xs px-3 py-1 rounded-full font-medium">
                NEW
              </span>
              <p className="flex items-center gap-2 text-indigo-600">
                <span className="text-sm">Try 30 days free EMI option</span>
                <ArrowRight className="w-3 h-3" />
              </p>
            </a>

            <h1 className="text-center lg:text-left text-neutral-900 text-4xl md:text-5xl lg:text-6xl font-bold max-w-[610px] mt-6 leading-tight">
              Get Your Loan
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 to-purple-600">
                {" "}
                Approved Fast
              </span>
            </h1>

            <p className="text-center lg:text-left text-base lg:text-lg text-neutral-600 max-w-xl mt-6">
              Quick, secure, and hassle-free loans with competitive rates. Apply
              online in minutes and get instant approval with flexible repayment
              options.
            </p>

            {/* <div className="flex items-center border gap-2 border-neutral-300 max-w-[440px] w-full rounded-full overflow-hidden mt-8 mx-auto lg:mx-0 bg-white shadow-sm">
              <input
                type="email"
                placeholder="Enter your email"
                className="w-full h-12 pl-6 outline-none text-sm bg-transparent text-neutral-600"
                required
              />
              <Link
                to="/signup"
                className="bg-indigo-600 hover:bg-indigo-700 active:scale-95 whitespace-nowrap px-6 h-10 rounded-full text-sm text-white flex items-center justify-center mr-1 transition-all"
              >
                Get Started
              </Link>
            </div> */}

            {/* Stats with Avatars */}
            <div className="flex items-center mt-10 mx-auto lg:mx-0 gap-6">
              <div className="flex -space-x-3">
                <img
                  src="https://images.unsplash.com/photo-1438761681033-6461ffad8d80?q=80&w=200"
                  alt="user"
                  className="w-10 h-10 object-cover rounded-full border-2 border-white hover:-translate-y-0.5 transition"
                />
                <img
                  src="https://images.unsplash.com/photo-1633332755192-727a05c4013d?q=80&w=200"
                  alt="user"
                  className="w-10 h-10 object-cover rounded-full border-2 border-white hover:-translate-y-0.5 transition"
                />
                <img
                  src="https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?q=80&w=200"
                  alt="user"
                  className="w-10 h-10 object-cover rounded-full border-2 border-white hover:-translate-y-0.5 transition"
                />
                <img
                  src="https://images.unsplash.com/photo-1494790108377-be9c29b29330?q=80&w=200"
                  alt="user"
                  className="w-10 h-10 object-cover rounded-full border-2 border-white hover:-translate-y-0.5 transition"
                />
              </div>

              <div>
                <div className="flex">
                  {Array(5)
                    .fill(0)
                    .map((_, i) => (
                      <svg
                        key={i}
                        className="w-4 h-4 text-transparent fill-[#FF8F20]"
                        viewBox="0 0 24 24"
                        fill="none"
                        stroke="currentColor"
                        strokeWidth="2"
                      >
                        <path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z" />
                      </svg>
                    ))}
                </div>
                <p className="text-xs text-neutral-600 font-medium">
                  Trusted by 50,000+ customers
                </p>
              </div>
            </div>
          </div>

          {/* Right - Circular Rotating Loan Cards */}
          <div className="w-full max-w-md lg:max-w-lg relative flex items-center justify-center">
            <div className="relative w-full max-w-[500px] aspect-square">
              {/* Orbiting loan cards */}
              <div className="absolute inset-0">
                {heroLoans.map((loan, index) => {
                  const totalLoans = heroLoans.length;
                  const anglePerLoan = 360 / totalLoans;
                  const currentAngle = anglePerLoan * (index - currentLoan);
                  const radius = 180; // Distance from center

                  // Calculate position
                  const angleInRadians = (currentAngle * Math.PI) / 180;
                  const x = Math.cos(angleInRadians) * radius;
                  const y = Math.sin(angleInRadians) * radius;

                  const isActive = index === currentLoan;

                  return (
                    <div
                      key={index}
                      className="absolute top-1/2 left-1/2 transition-all duration-700 ease-in-out"
                      style={{
                        transform: `translate(-50%, -50%) translate(${x}px, ${y}px)`,
                        zIndex: isActive ? 30 : 10,
                      }}
                    >
                      <div
                        className={`rounded-2xl bg-gradient-to-br ${loan.gradient} shadow-2xl flex items-center justify-center text-white transition-all duration-700 ${
                          isActive
                            ? "w-32 h-32 sm:w-36 sm:h-36 scale-125 opacity-100"
                            : "w-24 h-24 sm:w-28 sm:h-28 scale-100 opacity-60"
                        }`}
                      >
                        <div className="flex flex-col items-center justify-center p-4">
                          {loan.icon}
                        </div>
                      </div>
                    </div>
                  );
                })}
              </div>

              {/* Center info card */}
              <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-52 sm:w-56 z-40">
                <div className="bg-white rounded-2xl shadow-2xl p-6 border border-neutral-200">
                  <h3 className="text-xl font-bold text-neutral-900 mb-1">
                    {heroLoans[currentLoan].title}
                  </h3>
                  <p className="text-sm text-neutral-600 mb-4">
                    {heroLoans[currentLoan].subtitle}
                  </p>
                  <div className="text-2xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 to-purple-600 mb-1">
                    {heroLoans[currentLoan].rate}
                  </div>
                  <p className="text-xs text-neutral-500 mb-4">
                    {heroLoans[currentLoan].amount}
                  </p>
                  <Link
                    to="/signup"
                    className="w-full inline-flex items-center justify-center px-4 py-2 bg-gradient-to-r from-indigo-600 to-purple-600 text-white rounded-lg text-sm font-medium hover:shadow-lg transition-all"
                  >
                    Apply Now
                    <ArrowRight className="ml-2 w-4 h-4" />
                  </Link>
                </div>
              </div>

              {/* Dots indicator */}
              <div className="absolute -bottom-8 left-1/2 -translate-x-1/2 flex gap-2">
                {heroLoans.map((_, index) => (
                  <button
                    key={index}
                    onClick={() => setCurrentLoan(index)}
                    className={`h-2 rounded-full transition-all ${
                      index === currentLoan
                        ? "bg-indigo-600 w-8"
                        : "bg-neutral-300 w-2 hover:bg-neutral-400"
                    }`}
                    aria-label={`Go to loan ${index + 1}`}
                  />
                ))}
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Stats Section */}
      <section className="py-16 bg-white border-y border-neutral-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
            {stats.map((stat, index) => (
              <div key={index} className="text-center">
                <div className="text-3xl md:text-4xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 to-purple-600">
                  {stat.value}
                </div>
                <div className="text-sm text-neutral-600 mt-1">
                  {stat.label}
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section
        id="features"
        className="py-24 bg-gradient-to-b from-white to-neutral-50"
      >
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <div className="inline-flex items-center px-4 py-1.5 rounded-full bg-indigo-100 text-indigo-700 text-sm font-medium mb-4">
              <Sparkles className="w-4 h-4 mr-2" />
              Why Choose Us
            </div>
            <h2 className="text-4xl sm:text-5xl font-bold text-neutral-900 mb-4">
              Why Choose Credence?
            </h2>
            <p className="text-lg text-neutral-600 max-w-2xl mx-auto">
              We make borrowing simple, fast, and transparent with features
              designed for you.
            </p>
          </div>

          <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
            {features.map((feature, index) => (
              <div
                key={index}
                className="group p-6 rounded-xl bg-white border border-neutral-200 hover:border-indigo-300 hover:shadow-lg transition-all duration-300"
              >
                <div className="w-12 h-12 rounded-lg bg-indigo-100 text-indigo-600 flex items-center justify-center mb-4 group-hover:bg-indigo-600 group-hover:text-white transition-colors">
                  {feature.icon}
                </div>
                <h3 className="text-lg font-semibold text-neutral-900 mb-2">
                  {feature.title}
                </h3>
                <p className="text-neutral-600 text-sm">
                  {feature.description}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* How it works Section */}
      <section id="howitworks" className="py-24 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid lg:grid-cols-2 gap-12 items-center">
            <div className="space-y-6">
              <h2 className="text-3xl sm:text-4xl font-bold text-gray-900">
                Simple Process, Better Experience
              </h2>
              <p className="text-lg text-gray-600">
                Our streamlined application process ensures you get the funds
                you need without the hassle.
              </p>

              <div className="space-y-4">
                {benefits.map((benefit, index) => (
                  <div key={index} className="flex items-start gap-3">
                    <div className="flex-shrink-0 w-6 h-6 rounded-full bg-indigo-100 flex items-center justify-center mt-0.5">
                      <CheckCircle className="w-4 h-4 text-indigo-600" />
                    </div>
                    <span className="text-gray-700">{benefit}</span>
                  </div>
                ))}
              </div>

              <Link
                to="/signup"
                className="inline-flex items-center px-6 py-3 text-base font-medium text-white bg-indigo-600 rounded-lg hover:bg-indigo-700 transition-colors group mt-8"
              >
                Start Your Application
                <ArrowRight className="ml-2 w-5 h-5 group-hover:translate-x-1 transition-transform" />
              </Link>
            </div>

            <div className="bg-gradient-to-br from-indigo-50 to-purple-50 rounded-2xl shadow-xl p-8 border border-indigo-100">
              <h3 className="text-2xl font-bold text-gray-900 mb-6">
                How It Works
              </h3>
              <div className="space-y-6">
                {[
                  {
                    step: "01",
                    title: "Apply Online",
                    desc: "Fill out our simple online application form",
                  },
                  {
                    step: "02",
                    title: "Get Approved",
                    desc: "Receive instant approval within 24 hours",
                  },
                  {
                    step: "03",
                    title: "Upload Documents",
                    desc: "Submit required documents digitally",
                  },
                  {
                    step: "04",
                    title: "Receive Funds",
                    desc: "Get money directly in your bank account",
                  },
                ].map((item, index) => (
                  <div key={index} className="flex gap-4">
                    <div className="flex-shrink-0 w-12 h-12 rounded-lg bg-indigo-600 text-white font-bold flex items-center justify-center shadow-lg">
                      {item.step}
                    </div>
                    <div>
                      <h4 className="font-semibold text-gray-900 mb-1">
                        {item.title}
                      </h4>
                      <p className="text-sm text-gray-600">{item.desc}</p>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Loans Section */}
      <section id="loans" className="py-24 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <div className="inline-flex items-center px-4 py-1.5 rounded-full bg-indigo-100 text-indigo-700 text-sm font-medium mb-4">
              <Briefcase className="w-4 h-4 mr-2" />
              Our Loan Products
            </div>
            <h2 className="text-4xl sm:text-5xl font-bold text-neutral-900 mb-4">
              Choose Your Perfect
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 to-purple-600">
                {" "}
                Loan Plan
              </span>
            </h2>
            <p className="text-lg text-neutral-600 max-w-2xl mx-auto">
              Flexible financing solutions designed to help you achieve your
              goals faster.
            </p>
          </div>

          <div className="grid md:grid-cols-2 lg:grid-cols-2 gap-8">
            {loanTypes.map((loan, index) => (
              <div
                key={index}
                className={`relative group bg-white rounded-2xl border-2 transition-all duration-300 overflow-hidden ${
                  loan.popular
                    ? "border-indigo-500 shadow-2xl"
                    : "border-neutral-200 hover:border-indigo-300 hover:shadow-xl"
                }`}
              >
                {loan.popular && (
                  <div className="absolute top-0 right-0">
                    <div className="bg-gradient-to-r from-indigo-600 to-purple-600 text-white text-xs font-bold px-4 py-1.5 rounded-bl-lg">
                      MOST POPULAR
                    </div>
                  </div>
                )}

                <div className="p-8">
                  <div
                    className={`inline-flex p-4 rounded-2xl bg-gradient-to-br ${loan.gradient} mb-6 shadow-lg`}
                  >
                    <div className="text-white">{loan.icon}</div>
                  </div>

                  <h3 className="text-2xl font-bold text-neutral-900 mb-2">
                    {loan.title}
                  </h3>
                  <div className="flex items-baseline gap-2 mb-6">
                    <span className="text-3xl font-bold text-indigo-600">
                      {loan.rate}
                    </span>
                    <span className="text-neutral-500 text-sm">onwards</span>
                  </div>

                  <div className="space-y-3 mb-6 pb-6 border-b border-neutral-200">
                    <div className="flex items-center justify-between">
                      <span className="text-sm text-neutral-600">
                        Loan Amount
                      </span>
                      <span className="text-sm font-semibold text-neutral-900">
                        {loan.amount}
                      </span>
                    </div>
                    <div className="flex items-center justify-between">
                      <span className="text-sm text-neutral-600">Tenure</span>
                      <span className="text-sm font-semibold text-neutral-900">
                        {loan.tenure}
                      </span>
                    </div>
                  </div>

                  <ul className="space-y-3 mb-8">
                    {loan.features.map((feature, idx) => (
                      <li key={idx} className="flex items-start gap-3">
                        <div
                          className={`flex-shrink-0 w-5 h-5 rounded-full bg-gradient-to-br ${loan.gradient} flex items-center justify-center mt-0.5`}
                        >
                          <CheckCircle className="w-3 h-3 text-white" />
                        </div>
                        <span className="text-sm text-neutral-700">
                          {feature}
                        </span>
                      </li>
                    ))}
                  </ul>

                  <Link
                    to="/signup"
                    className={`group/btn relative w-full inline-flex items-center justify-center px-6 py-3.5 text-base font-semibold rounded-xl transition-all overflow-hidden ${
                      loan.popular
                        ? "bg-gradient-to-r from-indigo-600 to-purple-600 text-white shadow-lg hover:shadow-xl"
                        : "bg-neutral-900 text-white hover:bg-neutral-800"
                    }`}
                  >
                    <span className="relative z-10 flex items-center">
                      Apply Now
                      <ArrowUpRight className="ml-2 w-5 h-5 group-hover/btn:translate-x-1 group-hover/btn:-translate-y-1 transition-transform" />
                    </span>
                  </Link>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* FAQ Section */}
      <section
        id="faq"
        className="py-24 bg-gradient-to-b from-neutral-50 to-white"
      >
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <div className="inline-flex items-center px-4 py-1.5 rounded-full bg-indigo-100 text-indigo-700 text-sm font-medium mb-4">
              <Headphones className="w-4 h-4 mr-2" />
              Have Questions?
            </div>
            <h2 className="text-4xl sm:text-5xl font-bold text-neutral-900 mb-4">
              Frequently Asked
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 to-purple-600">
                {" "}
                Questions
              </span>
            </h2>
            <p className="text-lg text-neutral-600 max-w-2xl mx-auto">
              Everything you need to know about our loan products and services.
            </p>
          </div>

          <div className="space-y-4">
            {faqs.map((faq, index) => (
              <div
                key={index}
                className="bg-white border border-neutral-200 rounded-xl overflow-hidden hover:border-indigo-300 transition-colors"
              >
                <button
                  onClick={() => setOpenFaq(openFaq === index ? null : index)}
                  className="w-full px-6 py-5 flex items-center justify-between text-left group"
                >
                  <span className="text-base font-semibold text-neutral-900 pr-8 group-hover:text-indigo-600 transition-colors">
                    {faq.question}
                  </span>
                  <div
                    className={`flex-shrink-0 w-8 h-8 rounded-full bg-indigo-100 flex items-center justify-center transition-all ${
                      openFaq === index
                        ? "bg-indigo-600 text-white rotate-180"
                        : "text-indigo-600"
                    }`}
                  >
                    {openFaq === index ? (
                      <Minus className="w-4 h-4" />
                    ) : (
                      <Plus className="w-4 h-4" />
                    )}
                  </div>
                </button>
                <div
                  className={`overflow-hidden transition-all duration-300 ${
                    openFaq === index ? "max-h-96" : "max-h-0"
                  }`}
                >
                  <div className="px-6 pb-5 text-neutral-600 leading-relaxed">
                    {faq.answer}
                  </div>
                </div>
              </div>
            ))}
          </div>

          <div className="mt-12 text-center">
            <p className="text-neutral-600 mb-4">Still have questions?</p>
            <a
              href="#contact"
              className="inline-flex items-center px-6 py-3 text-base font-medium text-white bg-indigo-600 rounded-lg hover:bg-indigo-700 transition-colors group"
            >
              Contact Support
              <ArrowRight className="ml-2 w-5 h-5 group-hover:translate-x-1 transition-transform" />
            </a>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer id="contact" className="bg-neutral-900 text-neutral-300">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-12">
            <div className="space-y-4">
              <h3 className="text-white text-2xl font-bold bg-gradient-to-r from-indigo-400 to-purple-400 bg-clip-text text-transparent">
                Credence
              </h3>
              <p className="text-sm text-neutral-400 leading-relaxed">
                Fast, secure, and transparent loans for your financial needs.
              </p>
            </div>

            <div>
              <h4 className="text-white font-semibold mb-4 text-lg">
                Products
              </h4>
              <ul className="space-y-3 text-sm">
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    Personal Loan
                  </a>
                </li>
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    Home Loan
                  </a>
                </li>
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    Car Loan
                  </a>
                </li>
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    Education Loan
                  </a>
                </li>
              </ul>
            </div>

            <div>
              <h4 className="text-white font-semibold mb-4 text-lg">Company</h4>
              <ul className="space-y-3 text-sm">
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    About Us
                  </a>
                </li>
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    Careers
                  </a>
                </li>
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    Contact
                  </a>
                </li>
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    Blog
                  </a>
                </li>
              </ul>
            </div>

            <div>
              <h4 className="text-white font-semibold mb-4 text-lg">Legal</h4>
              <ul className="space-y-3 text-sm">
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    Privacy Policy
                  </a>
                </li>
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    Terms of Service
                  </a>
                </li>
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    Disclaimer
                  </a>
                </li>
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    Cookie Policy
                  </a>
                </li>
              </ul>
            </div>
          </div>

          <div className="border-t border-neutral-800 mt-12 pt-8 text-sm text-center">
            <p className="text-neutral-400">
              &copy; 2026 Credence. All rights reserved.
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default Home;
