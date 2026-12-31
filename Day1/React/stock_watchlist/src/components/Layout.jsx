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
 //main provides the main content area.
 //children displays whichever page App.jsx sends to Layout.

export default Layout;