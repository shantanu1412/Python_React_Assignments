function Sidebar({ currentPage, setCurrentPage }) {
    const pages = ["Dashboard", "Trades", "Add Trade"];

    return (
        <aside>
            <h2>Stock Watchlist</h2>

            <nav>
                {pages.map((page) => (
                    <button
                        key={page}
                        onClick={() => setCurrentPage(page)}
                        className={currentPage === page ? "active" : ""}
                    >
                        {page}
                    </button>
                ))}
            </nav>
        </aside>
    );
}

export default Sidebar;