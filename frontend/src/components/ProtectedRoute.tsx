import { ReactNode, useEffect, useState } from "react";
import { supabase } from "../lib/supabaseClient.ts";
import { useNavigate } from "react-router-dom";

interface ProtectedRouteProps {
  children: ReactNode;
}

export default function ProtectedRoute({ children }: ProtectedRouteProps) {
  const [loading, setLoading] = useState(true);
  const [authenticated, setAuthenticated] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    const checkAuth = async () => {
      const { data } = await supabase.auth.getUser();
      if (data.user) setAuthenticated(true);
      else navigate("/login");
      setLoading(false);
    };
    checkAuth();
  }, [navigate]);

  if (loading) return <p>Loading...</p>;
  return authenticated ? <>{children}</> : null;
}
