var flat = function(arr, n) {
    const res = [];
    const dfs = (a, depth) => {
        for (const item of a) {
            if (Array.isArray(item) && depth < n) dfs(item, depth + 1);
            else res.push(item);
        }
    };
    dfs(arr, 0);
    return res;
};
