import { useState, useEffect } from 'react';
import { ArrowRight, Shield, Clock, TrendingUp, CheckCircle, Users, Award, Zap, ChevronLeft, ChevronRight, CreditCard, Home as HomeIcon, Car, GraduationCap, Briefcase, PiggyBank } from 'lucide-react';
import { Link } from 'react-router-dom';

const Home = (p0: string, p1: () => Promise<void>) => {
  const [currentSlide, setCurrentSlide] = useState(0);

  const features = [
    {
      icon: <Clock className="w-6 h-6" />,
      title: "Quick Approval",
      description: "Get your loan approved in as little as 24 hours with our streamlined process."
    },
    {
      icon: <Shield className="w-6 h-6" />,
      title: "Secure & Safe",
      description: "Bank-level security to protect your personal and financial information."
    },
    {
      icon: <TrendingUp className="w-6 h-6" />,
      title: "Flexible Terms",
      description: "Choose repayment terms that fit your budget and financial goals."
    },
    {
      icon: <Zap className="w-6 h-6" />,
      title: "Instant Disbursal",
      description: "Once approved, funds are transferred directly to your account immediately."
    }
  ];

  const benefits = [
    "No hidden charges or fees",
    "Competitive interest rates",
    "Flexible repayment options",
    "Digital documentation process",
    "24/7 customer support",
    "Easy EMI calculator"
  ];

  const stats = [
    { value: "50K+", label: "Happy Customers" },
    { value: "₹500Cr+", label: "Loans Disbursed" },
    { value: "98%", label: "Approval Rate" },
    { value: "4.8★", label: "Customer Rating" }
  ];

  // Hero carousel slides with loan icons
  const heroSlides = [
    {
      icon: <CreditCard className="w-32 h-32" />,
      title: "Personal Loans",
      color: "from-indigo-500 to-purple-500"
    },
    {
      icon: <HomeIcon className="w-32 h-32" />,
      title: "Home Loans",
      color: "from-purple-500 to-pink-500"
    },
    {
      icon: <Car className="w-32 h-32" />,
      title: "Vehicle Loans",
      color: "from-pink-500 to-red-500"
    },
    {
      icon: <GraduationCap className="w-32 h-32" />,
      title: "Education Loans",
      color: "from-blue-500 to-indigo-500"
    },
    {
      icon: <Briefcase className="w-32 h-32" />,
      title: "Business Loans",
      color: "from-green-500 to-teal-500"
    }
  ];

  // Loan types for new section
  const loanTypes = [
    {
      icon: <CreditCard className="w-8 h-8" />,
      title: "Personal Loan",
      amount: "Up to ₹25 Lakhs",
      rate: "10.5% p.a. onwards",
      tenure: "12-60 months",
      features: ["Minimal documentation", "Quick disbursal", "Flexible tenure"]
    },
    {
      icon: <HomeIcon className="w-8 h-8" />,
      title: "Home Loan",
      amount: "Up to ₹5 Crores",
      rate: "8.5% p.a. onwards",
      tenure: "Up to 30 years",
      features: ["Tax benefits", "Balance transfer", "Top-up facility"]
    },
    {
      icon: <Car className="w-8 h-8" />,
      title: "Car Loan",
      amount: "Up to ₹1 Crore",
      rate: "9.0% p.a. onwards",
      tenure: "12-84 months",
      features: ["Zero down payment", "New & used cars", "Quick approval"]
    },
    {
      icon: <GraduationCap className="w-8 h-8" />,
      title: "Education Loan",
      amount: "Up to ₹50 Lakhs",
      rate: "9.5% p.a. onwards",
      tenure: "Up to 15 years",
      features: ["Moratorium period", "100% financing", "Covers all expenses"]
    },
    {
      icon: <Briefcase className="w-8 h-8" />,
      title: "Business Loan",
      amount: "Up to ₹75 Lakhs",
      rate: "11.0% p.a. onwards",
      tenure: "12-60 months",
      features: ["No collateral", "Working capital", "Fast processing"]
    },
    {
      icon: <PiggyBank className="w-8 h-8" />,
      title: "Gold Loan",
      amount: "Up to ₹1 Crore",
      rate: "7.5% p.a. onwards",
      tenure: "6-36 months",
      features: ["Instant approval", "Lowest interest", "Safe custody"]
    }
  ];

  // Auto-slide every 3 seconds
  useEffect(() => {
    const timer = setInterval(() => {
      setCurrentSlide((prev) => (prev + 1) % heroSlides.length);
    }, 3000);
    return () => clearInterval(timer);
  }, []);

  const nextSlide = () => {
    setCurrentSlide((prev) => (prev + 1) % heroSlides.length);
  };

  const prevSlide = () => {
    setCurrentSlide((prev) => (prev - 1 + heroSlides.length) % heroSlides.length);
  };

  return (
    <div className="min-h-screen bg-white">
      {/* Navbar */}
      <nav className="border-b border-gray-200 bg-white/80 backdrop-blur-sm sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <h1 className="text-2xl font-bold text-indigo-600">Credence</h1>
            </div>

            <div className="hidden md:flex items-center space-x-8">
              <a
                href="#features"
                className="text-sm font-medium text-gray-700 hover:text-indigo-600 transition-colors"
              >
                Features
              </a>
              <a
                href="#loans"
                className="text-sm font-medium text-gray-700 hover:text-indigo-600 transition-colors"
              >
                Loans
              </a>
              <a
                href="#benefits"
                className="text-sm font-medium text-gray-700 hover:text-indigo-600 transition-colors"
              >
                Benefits
              </a>
              <a
                href="#contact"
                className="text-sm font-medium text-gray-700 hover:text-indigo-600 transition-colors"
              >
                Contact
              </a>
            </div>

            <div className="flex items-center space-x-4">
              <Link
                to="/login"
                className="text-sm font-medium text-gray-700 hover:text-indigo-600 transition-colors"
              >
                Login
              </Link>
              <Link
                to="/signup"
                className="inline-flex items-center px-4 py-2 text-sm font-medium text-white bg-indigo-600 rounded-lg hover:bg-indigo-700 transition-colors"
              >
                Get Started
              </Link>
            </div>
          </div>
        </div>
      </nav>

      {/* Hero Section with Carousel */}
      <section className="relative overflow-hidden bg-gradient-to-br from-indigo-50 via-white to-purple-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24 lg:py-32">
          <div className="grid lg:grid-cols-2 gap-12 items-center">
            {/* Left Content */}
            <div className="space-y-8">
              <div className="inline-flex items-center px-3 py-1 rounded-full bg-indigo-100 text-indigo-700 text-sm font-medium">
                <Award className="w-4 h-4 mr-2" />
                Trusted by 50,000+ customers
              </div>

              <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold text-gray-900 leading-tight">
                Get Your Loan
                <span className="text-indigo-600"> Approved Fast</span>
              </h1>

              <p className="text-lg text-gray-600 leading-relaxed">
                Quick, secure, and hassle-free personal loans with competitive
                rates. Apply online in minutes and get instant approval.
              </p>

              <div className="flex flex-col sm:flex-row gap-4">
                <Link
                  to="/signup"
                  className="inline-flex items-center justify-center px-6 py-3 text-base font-medium text-white bg-indigo-600 rounded-lg hover:bg-indigo-700 transition-colors group"
                >
                  Apply Now
                  <ArrowRight className="ml-2 w-5 h-5 group-hover:translate-x-1 transition-transform" />
                </Link>

                <a
                  href="#features"
                  className="inline-flex items-center justify-center px-6 py-3 text-base font-medium text-indigo-600 bg-indigo-50 rounded-lg hover:bg-indigo-100 transition-colors"
                >
                  Learn More
                </a>
              </div>

              {/* Stats */}
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-6 pt-8 border-t border-gray-200">
                {stats.map((stat, index) => (
                  <div key={index}>
                    <div className="text-2xl font-bold text-gray-900">
                      {stat.value}
                    </div>
                    <div className="text-sm text-gray-600">{stat.label}</div>
                  </div>
                ))}
              </div>
            </div>

            {/* Right Carousel */}
            <div className="relative">
              <div className="relative w-full aspect-square max-w-md mx-auto">
                {/* Carousel Container */}
                <div className="relative h-full overflow-hidden">
                  {heroSlides.map((slide, index) => (
                    <div
                      key={index}
                      className={`absolute inset-0 transition-all duration-700 ease-in-out ${
                        index === currentSlide
                          ? "opacity-100 translate-x-0"
                          : index < currentSlide
                            ? "opacity-0 -translate-x-full"
                            : "opacity-0 translate-x-full"
                      }`}
                    >
                      <div
                        className={`w-full h-full bg-gradient-to-br ${slide.color} rounded-3xl shadow-2xl flex flex-col items-center justify-center p-8 text-white`}
                      >
                        <div className="mb-6 opacity-90">{slide.icon}</div>
                        <h3 className="text-2xl font-bold text-center">
                          {slide.title}
                        </h3>
                        <p className="text-sm mt-2 text-center opacity-90">
                          Quick & Easy Process
                        </p>
                      </div>
                    </div>
                  ))}
                </div>

                {/* Navigation Arrows */}
                <button
                  onClick={prevSlide}
                  className="absolute left-4 top-1/2 -translate-y-1/2 w-10 h-10 rounded-full bg-white/90 shadow-lg flex items-center justify-center hover:bg-white transition-all group"
                  aria-label="Previous slide"
                >
                  <ChevronLeft className="w-6 h-6 text-gray-700 group-hover:text-indigo-600" />
                </button>
                <button
                  onClick={nextSlide}
                  className="absolute right-4 top-1/2 -translate-y-1/2 w-10 h-10 rounded-full bg-white/90 shadow-lg flex items-center justify-center hover:bg-white transition-all group"
                  aria-label="Next slide"
                >
                  <ChevronRight className="w-6 h-6 text-gray-700 group-hover:text-indigo-600" />
                </button>

                {/* Dots Indicator */}
                <div className="absolute -bottom-8 left-1/2 -translate-x-1/2 flex gap-2">
                  {heroSlides.map((_, index) => (
                    <button
                      key={index}
                      onClick={() => setCurrentSlide(index)}
                      className={`w-2 h-2 rounded-full transition-all ${
                        index === currentSlide
                          ? "bg-indigo-600 w-8"
                          : "bg-gray-300 hover:bg-gray-400"
                      }`}
                      aria-label={`Go to slide ${index + 1}`}
                    />
                  ))}
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Loans Section */}
      <section id="loans" className="py-24 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl sm:text-4xl font-bold text-gray-900 mb-4">
              Explore Our Loan Products
            </h2>
            <p className="text-lg text-gray-600 max-w-2xl mx-auto">
              Choose from our wide range of loan products designed to meet your
              financial needs.
            </p>
          </div>

          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
            {loanTypes.map((loan, index) => (
              <div
                key={index}
                className="group bg-white rounded-xl border border-gray-200 hover:border-indigo-300 hover:shadow-xl transition-all duration-300 p-6"
              >
                <div className="flex items-start justify-between mb-4">
                  <div className="w-14 h-14 rounded-lg bg-indigo-100 text-indigo-600 flex items-center justify-center group-hover:bg-indigo-600 group-hover:text-white transition-colors">
                    {loan.icon}
                  </div>
                  <span className="text-xs font-medium text-indigo-600 bg-indigo-50 px-3 py-1 rounded-full">
                    {loan.rate}
                  </span>
                </div>

                <h3 className="text-xl font-bold text-gray-900 mb-2">
                  {loan.title}
                </h3>

                <div className="space-y-2 mb-4">
                  <div className="flex items-center justify-between text-sm">
                    <span className="text-gray-600">Loan Amount:</span>
                    <span className="font-semibold text-gray-900">
                      {loan.amount}
                    </span>
                  </div>
                  <div className="flex items-center justify-between text-sm">
                    <span className="text-gray-600">Tenure:</span>
                    <span className="font-semibold text-gray-900">
                      {loan.tenure}
                    </span>
                  </div>
                </div>

                <div className="border-t border-gray-200 pt-4 mb-4">
                  <ul className="space-y-2">
                    {loan.features.map((feature, idx) => (
                      <li
                        key={idx}
                        className="flex items-start gap-2 text-sm text-gray-600"
                      >
                        <CheckCircle className="w-4 h-4 text-green-500 mt-0.5 flex-shrink-0" />
                        <span>{feature}</span>
                      </li>
                    ))}
                  </ul>
                </div>

                <Link
                  to="/signup"
                  className="block w-full text-center px-4 py-2.5 text-sm font-medium text-indigo-600 bg-indigo-50 rounded-lg hover:bg-indigo-100 transition-colors group-hover:bg-indigo-600 group-hover:text-white"
                >
                  Apply Now
                </Link>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section id="features" className="py-24 bg-gray-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl sm:text-4xl font-bold text-gray-900 mb-4">
              Why Choose Credence?
            </h2>
            <p className="text-lg text-gray-600 max-w-2xl mx-auto">
              We make borrowing simple, fast, and transparent with features
              designed for you.
            </p>
          </div>

          <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
            {features.map((feature, index) => (
              <div
                key={index}
                className="group p-6 rounded-xl bg-white border border-gray-200 hover:border-indigo-300 hover:shadow-lg transition-all duration-300"
              >
                <div className="w-12 h-12 rounded-lg bg-indigo-100 text-indigo-600 flex items-center justify-center mb-4 group-hover:bg-indigo-600 group-hover:text-white transition-colors">
                  {feature.icon}
                </div>
                <h3 className="text-lg font-semibold text-gray-900 mb-2">
                  {feature.title}
                </h3>
                <p className="text-gray-600">{feature.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Benefits Section */}
      <section id="benefits" className="py-24 bg-white">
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

      {/* Footer */}
      <footer className="bg-gray-900 text-gray-300">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
          <div className="grid md:grid-cols-4 gap-8">
            <div className="space-y-4">
              <h3 className="text-white text-xl font-bold">Credence</h3>
              <p className="text-sm">
                Fast, secure, and transparent personal loans for your financial
                needs.
              </p>
            </div>

            <div>
              <h4 className="text-white font-semibold mb-4">Products</h4>
              <ul className="space-y-2 text-sm">
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    Personal Loan
                  </a>
                </li>
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    Business Loan
                  </a>
                </li>
                <li>
                  <a href="#" className="hover:text-white transition-colors">
                    EMI Calculator
                  </a>
                </li>
              </ul>
            </div>

            <div>
              <h4 className="text-white font-semibold mb-4">Company</h4>
              <ul className="space-y-2 text-sm">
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
              </ul>
            </div>

            <div>
              <h4 className="text-white font-semibold mb-4">Legal</h4>
              <ul className="space-y-2 text-sm">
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
              </ul>
            </div>
          </div>

          <div className="border-t border-gray-800 mt-12 pt-8 text-sm text-center">
            <p>&copy; 2026 Credence. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default Home;