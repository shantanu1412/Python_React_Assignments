
import { useState } from "react";

import Card from "../components/Card";
import TradeTable from "../components/TradeTable";
import Filters from "../components/Filters";
import SummaryBar from "../components/SummaryBar";
import Paginations from "../components/Paginations";
import TradeForm from "../components/TradeForm";
import Modal from "../components/Modal";
import style from "./TradesPage.module.css";

//import { trades as initialTrades } from "../data/trades";

function TradesPage({trades,setTrades}) {
  //const [trades, setTrades] = useState(initialTrades);

  const [searchText, setSearchText] = useState("");
  const [sideFilter, setSideFilter] = useState("ALL");
  const [minValue, setMinValue] = useState("");
  const [fromDate, setFromDate] = useState("");
  const [toDate, setToDate] = useState("");
  const [editingTrade, setEditingTrade] = useState(null);
  const [currentPage, setCurrentPage] = useState(1);
  const [showDeleteModal, setShowDeleteModal] = useState(false);
  const [tradeToDelete, setTradeToDelete] = useState(null);

  const tradesPerPage = 5;

  // Filter trades
  const filteredTrades = trades.filter((trade) => {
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
    .reduce(
      (total, trade) => total + trade.quantity * trade.price,
      0
    );

  const totalSell = filteredTrades
    .filter((trade) => trade.side === "SELL")
    .reduce(
      (total, trade) => total + trade.quantity * trade.price,
      0
    );

  const netValue = totalBuy - totalSell;

  // Pagination
  const totalPages = Math.max(
    1,
    Math.ceil(filteredTrades.length / tradesPerPage)
  );

  const startIndex = (currentPage - 1) * tradesPerPage;

  const currentTrades = filteredTrades.slice(
    startIndex,
    startIndex + tradesPerPage
  );

  // Handle add trade 
  // Add or update trade
function handleAddTrade(tradeData) {

  if (editingTrade) {
    // Update existing trade
    setTrades((previousTrades) =>
      previousTrades.map((trade) =>
        trade.id === editingTrade.id
          ? { ...trade, ...tradeData }
          : trade
      )
    );

    setEditingTrade(null);

  } else {
    // Add new trade with unique ID
    setTrades((previousTrades) => {
      const newId = previousTrades.length > 0
        ? Math.max(...previousTrades.map((trade) => trade.id)) + 1
        : 1;

      return [
        ...previousTrades,
        { ...tradeData, id: newId }
      ];
    });
  }

  setCurrentPage(1);
}

// Load selected trade into form
function handleEditTrade(trade) {
  setEditingTrade(trade);
}

  // Delete trade
  function handleDeleteTrade(id) {
    setTradeToDelete(id);
    setShowDeleteModal(true);
}
// confirms delete trade
function confirmDeleteTrade() {
    setTrades((previousTrades) =>
        previousTrades.filter((trade) => trade.id !== tradeToDelete)
    );

    setShowDeleteModal(false);
    setTradeToDelete(null);
}

  return (
    <div className={style.trade_section}>

      <Card title="Trades">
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
            setCurrentPage(1);
          }}
        />

        <SummaryBar
         

           trades={trades}
        />

        <TradeTable
          trades={currentTrades}
          searchText={searchText}
          onDeleteTrade={handleDeleteTrade}
          onEditTrade={handleEditTrade}
        />

        <Paginations
          currentPage={currentPage}
          totalPages={totalPages}
          onPageChange={setCurrentPage}
        />
      </Card>

      <Card title="Summary">
        <TradeForm
        onAddTrade={handleAddTrade}
        editingTrade={editingTrade}
        onCancelEdit={() => setEditingTrade(null)}/>
      </Card>
      {showDeleteModal && (
       <Modal
            title="Delete Trade"
            onClose={() => {
                setShowDeleteModal(false);
                setTradeToDelete(null);
            }}
            onConfirm={confirmDeleteTrade}
        >
        <p>Are you sure you want to delete this trade?</p>
    </Modal>
)}

    </div>
  );
}

export default TradesPage;
