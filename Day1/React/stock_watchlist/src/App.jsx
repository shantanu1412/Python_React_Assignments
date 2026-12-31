{/*import Headder from './components/Headder';
import Stock_card from './components/Stock_card';
import Footer from './components/Footer';
import Summary_card from './components/Summary_card'
//import {stocks} from './data/stocks';
import Holding_stocks from './components/Holdings_table'
import QuantityInput from './components/quantityInput';
import Counter from "./components/counter";
import SideToggle from "./components/sideToggle";
import TradeForm from "./components/TradeForm";
import { useState,useEffect } from "react";
import { stocks as initialStocks } from "./data/stocks";
import AddStock from "./components/AddStocks";
import { trades as initialTrades} from "./data/trades";
//import SearchBar from "./components/SearchBar";
//import TradeTable from "./components/TradeTable";
//import Filters from "./components/Filters";
//import SummaryBar from "./components/SummaryBar";
//import Paginations from "./components/Paginations";
//import TradesPage from "./pages/TradesPage";
//import { trades as initialTrades } from "../data/trades";
//import './App.css';*/}

import Headder from './components/Headder';
import Stock_card from './components/Stock_card';
import Footer from './components/Footer';
import Summary_card from './components/Summary_card';
import Holding_stocks from './components/Holdings_table';
import QuantityInput from './components/quantityInput';
import Counter from "./components/counter";
import SideToggle from "./components/sideToggle";
//import { trades as initialTrades } from "./data/trades";
import { useState, useEffect } from "react";
import { stocks as initialStocks } from "./data/stocks";
import AddStock from "./components/AddStocks";
import TradesPage from "./pages/TradesPage";
import DashboardPage from "./pages/DashboardPage";
import Layout from "./components/Layout";
import TradeForm from "./components/TradeForm";
import useFetch from "./hooks/useFetch";
import HoldingsTable from "./components/HoldingsTable";
import useAutoRefresh from "./hooks/useAutoRefresh";
import LivePricesTable from "./components/LivePricesTable";

import './App.css';

function App(){

  // const stocks = [
  //   { symbol: 'Thinqloud', name: 'Thinqloud Solutions', price: 150.25, change: 1.5 },
  //   { symbol: 'GOOGL', name: 'Alphabet Inc.', price: 2800.75, change: -0.8 },
  //   { symbol: 'AMZN', name: 'Amazon.com Inc.', price: 3500.10, change: -1.3 },
  //   { symbol: 'TCS', name: 'Tata Consultancy Services', price: 300.50, change: 1.2 },
  // ];
  const [stocks, setStocks] = useState(initialStocks);
  const [filter, setFilter] = useState("ALL");
  const [searchTerm, setSearchTerm] = useState("");
  //const [searchText, setSearchText] = useState("");
  //const [sideFilter, setSideFilter] = useState("ALL");
  //const [aboveLimit, setAboveLimit] = useState(false);
  //const [sortOrder, setSortOrder] = useState("DESC");
  //const [trades, setTrades] = useState(initialTrades)
  //const [fromDate, setFromDate] = useState("");
  //const [toDate, setToDate] = useState("");
  //const [minValue, setMinValue] = useState("");
  //const [currentPage, setCurrentPage] = useState(1);

  //const tradesPerPage = 5;

  {/*const [trades, setTrades] = useState([]);
  
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);*/}
  const [currentPage , setCurrenPage] = useState("Dashboard");
  const {
    data: trades,
    setData : setTrades,
    loading: tradesLoading,
    error: tradesError,
    refetch: refetchTrades
} = useFetch("/trades.json");

const {
    data: holdings,
    loading: holdingsLoading,
    error: holdingsError,
    refetch: refetchHoldings
} = useFetch("/holdings.json");

const {
    data: prices,
    loading: pricesLoading,
    error: pricesError,
    isPaused,
    lastUpdated,
    togglePause
} = useAutoRefresh("/prices.json",5000,
    currentPage === "Dashboard");

  {/*useEffect(() => {
    if (currentPage !== "Trades") return;

    async function loadTrades() {
        try {
            setLoading(true);
            setError(null);

            // Temporary delay for testing
            await new Promise((r) => setTimeout(r, 1000));

            const res = await fetch("/trades.json");

            if (!res.ok) {
                throw new Error(`Server returned ${res.status}`);
            }

            const contentType = res.headers.get("content-type");

            if (!contentType || !contentType.includes("application/json")) {
                throw new Error("Invalid response: Expected JSON");
            }

            const data = await res.json();
            setTrades(data);

        } catch (err) {
            setError(err.message);

        } finally {
            setLoading(false);
        }
    }

    loadTrades();
}, [currentPage]);*/}

useEffect(() => {
    if (!tradesLoading && !tradesError) {
        document.title = `Trades (${trades?.length || 0})`;
    }
}, [trades, tradesLoading, tradesError]);





  

  

 
 // Filter trades
    {/*const filteredTrades = trades.filter((trade) => {

        const symbolMatch = trade.symbol
            .toLowerCase()
            .includes(searchText.toLowerCase());

        const sideMatch =
            sideFilter === "ALL" || trade.side === sideFilter;

        const tradeValue = trade.quantity * trade.price;

        const valueMatch =
            minValue === "" || tradeValue >= Number(minValue);

        const fromDateMatch =
            fromDate === "" || trade.date >= fromDate;

        const toDateMatch =
            toDate === "" || trade.date <= toDate;

        return (
            symbolMatch &&
            sideMatch &&
            valueMatch &&
            fromDateMatch &&
            toDateMatch
        );
    });

// Summary calculations
    const totalBuy = filteredTrades
        .filter((trade) => trade.side === "BUY")
        .reduce((total, trade) => total + trade.quantity * trade.price, 0);

    const totalSell = filteredTrades
        .filter((trade) => trade.side === "SELL")
        .reduce((total, trade) => total + trade.quantity * trade.price, 0);

    const netValue = totalBuy - totalSell;

    // Pagination calculations
    const totalPages = Math.max(
        1,
        Math.ceil(filteredTrades.length / tradesPerPage)
    );

    const startIndex = (currentPage - 1) * tradesPerPage;

    const currentTrades = filteredTrades.slice(
        startIndex,
        startIndex + tradesPerPage
    );
    //const totalValue = filteredTrades.reduce((total, trade) => {
      //  return total + (trade.quantity * trade.price);
        //}, 0);*/}

  function handleAddStock(newStock) {
    if (!newStock.symbol) {
        alert("Symbol cannot be empty");
        return;
    }

    const alreadyExists = stocks.some(
        (stock) => stock.symbol.toUpperCase() === newStock.symbol
    );

    if (alreadyExists) {
        alert("Stock already exists");
        return;
    }

    setStocks([...stocks, newStock]);
}

function handleRemoveStock(id) {
    const updatedStocks = stocks.filter(
        (stock) => stock.id !== id
    );

    setStocks(updatedStocks);
}

const filteredByType = stocks.filter((stock) => {
    if (filter === "GAINERS") {
        return stock.change > 0;
    }

    if (filter === "LOSERS") {
        return stock.change < 0;
    }

    return true;
});

const filteredStocks = filteredByType.filter((stock) => {
    return (
        stock.symbol.toLowerCase().includes(searchTerm.toLowerCase()) ||
        stock.name.toLowerCase().includes(searchTerm.toLowerCase())
    );
});

{/*function handleDeleteTrade(id) {
    const confirmDelete = window.confirm(
        "Are you sure you want to delete this trade?"
    );

    if (!confirmDelete) return;

    const updatedTrades = trades.filter(
        (trade) => trade.id !== id
    );

    setTrades(updatedTrades);

    const updatedTotalPages = Math.max(
        1,
        Math.ceil(
            updatedTrades.filter((trade) => {
                const symbolMatch = trade.symbol
                    .toLowerCase()
                    .includes(searchText.toLowerCase());

                const sideMatch =
                    sideFilter === "ALL" || trade.side === sideFilter;

                const valueMatch =
                    minValue === "" ||
                    trade.quantity * trade.price >= Number(minValue);

                const fromMatch =
                    fromDate === "" || trade.date >= fromDate;

                const toMatch =
                    toDate === "" || trade.date <= toDate;

                return symbolMatch && sideMatch && valueMatch && fromMatch && toMatch;
            }).length / tradesPerPage
        )
    );

    if (currentPage > updatedTotalPages) {
        setCurrentPage(updatedTotalPages);
    }
}*/}

    // Reset page when filters change
    /*useEffect(() => {
        setCurrentPage(1);
    }, [searchText, sideFilter, minValue, fromDate, toDate]);

    // Correct page if deleting trades reduces the page count
    useEffect(() => {
        if (currentPage > totalPages) {
            setCurrentPage(totalPages);
        }
    }, [currentPage, totalPages]);*/



  return(
    <div className = "app">
      <Headder />

      <p className = "count">
        {stocks.length} Stocks Watching</p>

    <div className="filters">
      <button onClick={() => setFilter("ALL")}>All</button>
      <button onClick={() => setFilter("GAINERS")}>Gainers</button>
      <button onClick={() => setFilter("LOSERS")}>Losers</button>
    </div>

    <input
      className="search-input"
      type="text"
      placeholder="Search stock..."
      value={searchTerm}
      onChange={(event) => setSearchTerm(event.target.value)}
      />

     <p>
    Showing {filteredStocks.length} of {stocks.length} stocks
    </p>


      <div className = "stock-container"></div>
        
          <Stock_card
             stocks={filteredStocks}
         onRemoveStock={handleRemoveStock} 
          />
        
      

      <AddStock onAddStock={handleAddStock} />
      
      <section className="Summary_cardSection">
        <Summary_card stocks={stocks} />  
      </section>
      
       <section className="holdings_section">
                <Holding_stocks />
       </section>

       <Counter />

       <SideToggle />

       <QuantityInput />
       
       
    {/*<section className="trade_section">

            <h1>Trade Blotter</h1>

            <Filters
                searchText={searchText}
                setSearchText={setSearchText}
                sideFilter={sideFilter}
                setSideFilter={setSideFilter}
                minValue={minValue}
                setMinValue={setMinValue}
                fromDate={fromDate}
                setFromDate={setFromDate}
                toDate={toDate}
                setToDate={setToDate}
                setCurrentPage={setCurrentPage}
                onClear={() => {
                    setSearchText("");
                    setSideFilter("ALL");
                    setMinValue("");
                    setFromDate("");
                    setToDate("");
                }}
            />

            <SummaryBar
                count={filteredTrades.length}
                totalBuy={totalBuy}
                totalSell={totalSell}
                netValue={netValue}
            />

            <TradeTable
                trades={currentTrades}
                searchText={searchText}
                onDeleteTrade={handleDeleteTrade}
            />

           <Paginations
           currentPage={currentPage}
           totalPages={totalPages}
           onPageChange={setCurrentPage}
           />

     </section>*/}
     <section>
       {/* <TradesPage  
        trades={trades}
        setTrades={setTrades}/>
        <DashboardPage trades={trades} />*/}

        <Layout
                currentPage={currentPage}
                setCurrentPage={setCurrenPage}>
            
        {currentPage === "Dashboard" && (
          <>
        <DashboardPage trades={trades || []} />
               <section>
                    <h2>Live Stock Prices</h2>

                    <button onClick={togglePause}>
                        {isPaused ? "Resume" : "Pause"}
                    </button>

                    <p>
                        Status: {isPaused ? "Paused" : "Running"}
                    </p>

                    <p>
                        Last updated:{" "}
                        {lastUpdated
                            ? lastUpdated.toLocaleTimeString("en-GB")
                            : "Not updated yet"}
                    </p>

                    {pricesLoading ? (
                        <p>Loading prices...</p>
                    ) : pricesError ? (
                        <p style={{ color: "red" }}>
                            Unable to load prices: {pricesError}
                        </p>
                    ) : (
                        <LivePricesTable
                            holdings={holdings || []}
                            prices={prices || []}
                        />
                    )}
                </section>

                <section>
                    <h2>Python Holdings</h2>

                    <button onClick={refetchHoldings}>
                        Refresh Holdings
                    </button>

                    {holdingsLoading ? (
                        <p>Loading...</p>
                    ) : holdingsError ? (
                        <div>
                            <p style={{ color: "red" }}>
                                Unable to load holdings: {holdingsError}
                            </p>

                            <button onClick={refetchHoldings}>
                                Retry
                            </button>
                        </div>
                    ) : (
                        <HoldingsTable holdings={holdings || []} />
                    )}
                </section>

            </>
        )}

                {currentPage === "Trades" && (
                    tradesLoading ? (
                        <p>Loading trades...</p>
                    ) : tradesError ? (
                        <div>
                            <p style={{ color: "red" }}>
                                Failed to load trades: {tradesError}
                            </p>
                            <button onClick={refetchTrades}>Retry</button>
                        </div>
                    ) : (
                        <div>
                            <button onClick={refetchTrades}>Refresh</button>
                            <TradesPage
                                trades={trades || []}
                                setTrades={setTrades}
                            />
                        </div>
                    )
                )}

                {currentPage === "Add Trade" && (
                    <TradeForm
                        onAddTrade={(tradeData) => {
                            const newId = trades.length > 0
                                ? Math.max(...trades.map((trade) => trade.id)) + 1
                                : 1;

                            setTrades((previousTrades) => [
                                ...previousTrades,
                                { ...tradeData, id: newId }
                            ]);

                            setCurrenPage("Trades");
                        }}
                    />
                )}
            </Layout>
     </section>
       <section> <Footer />  </section>
      
      </div>
   
  );

}

export default App;
