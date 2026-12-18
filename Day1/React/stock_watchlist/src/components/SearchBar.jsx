import style from "./SearchBar.module.css";

function SearchBar({searchText,onSearchChange}){
    return(
         <input
            className={style.search_input}
            type="text"
            placeholder="Search by symbol..."
            value={searchText}
            onChange={(event) => onSearchChange(event.target.value)}
        />

    );
}

export default SearchBar;