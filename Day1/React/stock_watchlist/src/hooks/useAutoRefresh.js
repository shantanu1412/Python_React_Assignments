
import { useState, useEffect, useCallback } from "react";

function useAutoRefresh(url, interval = 5000,  enabled = true) {
    const [data, setData] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [isPaused, setIsPaused] = useState(false);
    const [lastUpdated, setLastUpdated] = useState(null);

    const togglePause = useCallback(() => {
        setIsPaused((previous) => !previous);
    }, []);

    const [isVisible, setIsVisible] = useState(
     document.visibilityState === "visible"
    );

    useEffect(() => {
    function handleVisibilityChange() {
        setIsVisible(document.visibilityState === "visible");
    }

    document.addEventListener("visibilitychange", handleVisibilityChange);

    return () => {
        document.removeEventListener(
            "visibilitychange",
            handleVisibilityChange
        );
     };
  }, []);

    useEffect(() => {
        if (isPaused || !isVisible || !enabled) return;

        let isActive = true;
        let controller;
        let requestId = 0;

        async function fetchPrices() {
            const currentRequestId = ++requestId;

            controller?.abort();
            controller = new AbortController();

            try {
                setLoading(true);
                setError(null);

                const response = await fetch(url, {
                    signal: controller.signal
                });

                if (!response.ok) {
                    throw new Error(`Server returned ${response.status}`);
                }

                const result = await response.json();

                if (
                    isActive &&
                    currentRequestId === requestId
                ) {
                    setData(result);
                    setLastUpdated(new Date());
                    setError(null);
                }

            } catch (err) {
                if (
                    err.name !== "AbortError" &&
                    isActive &&
                    currentRequestId === requestId
                ) {
                    setError(err.message);
                }

            } finally {
                if (
                    isActive &&
                    currentRequestId === requestId
                ) {
                    setLoading(false);
                }
            }
        }

        fetchPrices();

        const timer = setInterval(fetchPrices, interval);

        return () => {
            isActive = false;
            clearInterval(timer);
            controller?.abort();
        };

    }, [url, interval, isPaused , isVisible ,enabled]);

    return {
        data,
        loading,
        error,
        isPaused,
        lastUpdated,
        togglePause
    };
}

export default useAutoRefresh;
