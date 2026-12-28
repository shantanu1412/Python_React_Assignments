import style from "./Filters.module.css";


function Filters({
    searchText,
    setSearchText,
    sideFilter,
    setSideFilter,
    minValue,
    setMinValue,
    fromDate,
    setFromDate,
    toDate,
    setToDate,
    setCurrentPage,
    onClear
}) {

    function handleSearchChange(value) {
        setSearchText(value);
        setCurrentPage(1);
    }

    function handleSideChange(value) {
        setSideFilter(value);
        setCurrentPage(1);
    }

    function handleMinValueChange(value) {
        setMinValue(value);
        setCurrentPage(1);
    }

    function handleFromDateChange(value) {
        setFromDate(value);
        setCurrentPage(1);
    }

    function handleToDateChange(value) {
        setToDate(value);
        setCurrentPage(1);
    }

    return (
        <div className={style.trade_filters}>

            {/* Search by Symbol */}
            <input
                type="text"
                placeholder="Search symbol..."
                value={searchText}
                onChange={(e) => handleSearchChange(e.target.value)}
            />

            {/* Filter by BUY or SELL */}
            <select
                value={sideFilter}
                onChange={(e) => handleSideChange(e.target.value)}
            >
                <option value="ALL">All</option>
                <option value="BUY">Buy</option>
                <option value="SELL">Sell</option>
            </select>

            {/* Minimum Trade Value */}
            <input
                type="number"
                placeholder="Minimum value"
                min="0"
                value={minValue}
                onChange={(e) => handleMinValueChange(e.target.value)}
            />

            {/* From Date */}
            <label>From:</label>
            <input
                type="date"
                value={fromDate}
                onChange={(e) => handleFromDateChange(e.target.value)}
            />

            {/* To Date */}
            <label>To:</label>
            <input
                type="date"
                value={toDate}
                onChange={(e) => handleToDateChange(e.target.value)}
            />

            {/* Clear Filters */}
            <button onClick={() => {
                onClear();
                setCurrentPage(1);
            }}>
                Clear Filters
            </button>

        </div>
    );
}

export default Filters;
