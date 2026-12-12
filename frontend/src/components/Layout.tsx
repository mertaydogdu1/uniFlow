import { NavLink, Outlet } from "react-router-dom";

export default function Layout() {
  return (
    <div className="app">
      <header className="topbar">
        <NavLink to="/" className="brand">
          UniFlow <span>AI</span>
        </NavLink>
        <nav>
          <NavLink to="/" end>
            Yeni başvuru
          </NavLink>
          <NavLink to="/gorevler">Görevlerim</NavLink>
        </nav>
      </header>

      <div className="prototype-note">Prototip: bu ekranlar sahte (örnek) veriyle çalışıyor.</div>

      <main className="content">
        <Outlet />
      </main>

      {/* İş kuralı: bu uyarı her ekranda görünür. */}
      <footer className="disclaimer">
        UniFlow AI yalnızca yüklediğiniz belgedeki bilgileri düzenler. <strong>Başvurunun kabulü garanti edilmez</strong>;
        bilgileri resmi belgeden kontrol etmek ve son kararı vermek size aittir.
      </footer>
    </div>
  );
}
