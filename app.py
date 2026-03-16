import streamlit as st

from sgi.db import init_db
from sgi.ui.dashboard import render as render_dashboard
from sgi.ui.process_map import render as render_process_map
from sgi.ui.assets_27001 import render as render_assets
from sgi.ui.bia_22301 import render as render_bia
from sgi.ui.risk_matrix import render as render_risks
from sgi.ui.audits import render as render_audits


def _inject_css() -> None:
    st.markdown(
        """
        <style>
          /* Layout */
          .block-container { padding-top: 1.2rem; padding-bottom: 2rem; }

          /* Typography */
          h1, h2, h3 { letter-spacing: -0.02em; }

          /* Cards */
          .kpi-card {
            background: rgba(255,255,255,0.06);
            border: 1px solid rgba(255,255,255,0.10);
            border-radius: 14px;
            padding: 14px 16px;
          }
          .kpi-title { font-size: 0.85rem; opacity: 0.85; margin-bottom: 0.25rem; }
          .kpi-value { font-size: 1.55rem; font-weight: 700; }
          .kpi-sub { font-size: 0.85rem; opacity: 0.75; margin-top: 0.15rem; }

          .module-card {
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.10);
            border-radius: 14px;
            padding: 14px 16px;
            margin-bottom: 12px;
          }
          .module-title { font-weight: 700; font-size: 1.0rem; margin-bottom: 0.25rem; }
          .module-meta { font-size: 0.85rem; opacity: 0.80; }

          .pill {
            display: inline-block;
            padding: 0.15rem 0.55rem;
            border-radius: 999px;
            font-size: 0.78rem;
            border: 1px solid rgba(255,255,255,0.14);
            background: rgba(255,255,255,0.05);
            margin-right: 0.35rem;
          }

          /* Data editor */
          div[data-testid="stDataFrame"] { border-radius: 14px; overflow: hidden; border: 1px solid rgba(255,255,255,0.08); }

          /* Sidebar */
          section[data-testid="stSidebar"] { border-right: 1px solid rgba(255,255,255,0.10); }
        </style>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    st.set_page_config(
        page_title="SGI ISO - Prototipo",
        page_icon="🧩",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    _inject_css()

    # DB init (creates schema + seed data)
    init_db()

    st.sidebar.markdown("### SGI basado en ISO")
    module = st.sidebar.radio(
        "Navegación",
        [
            "Dashboard",
            "Mapa de Procesos",
            "Seguridad de la Información (ISO 27001)",
            "Continuidad del Negocio (ISO 22301)",
            "Gestión de Riesgos",
            "Auditorías",
        ],
        index=0,
    )

    st.sidebar.markdown("---")
    st.sidebar.caption(
        "Prototipo funcional: datos en SQLite local, interfaz tipo dashboard, CRUD básico por módulo."
    )

    if module == "Dashboard":
        render_dashboard()
    elif module == "Mapa de Procesos":
        render_process_map()
    elif module == "Seguridad de la Información (ISO 27001)":
        render_assets()
    elif module == "Continuidad del Negocio (ISO 22301)":
        render_bia()
    elif module == "Gestión de Riesgos":
        render_risks()
    elif module == "Auditorías":
        render_audits()


if __name__ == "__main__":
    main()
