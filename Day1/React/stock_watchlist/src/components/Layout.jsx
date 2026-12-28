import Sidebar from "./Sidebar";

function Layout({ currentPage, setCurrentPage, children }) {
    return (
        <div className="app_layout">
            <Sidebar
                currentPage={currentPage}
                setCurrentPage={setCurrentPage}
            />

            <main className="main_content">
                {children}
            </main>
        </div>
    );
}

export default Layout;