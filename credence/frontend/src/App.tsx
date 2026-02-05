import { Route, Routes } from "react-router-dom";
import Home from "./pages/Home";
import User from "./pages/User";

const App = () => {
  return (
    <div>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/user" element={<User />} />
      </Routes>
    </div>
  );
};

export default App;
