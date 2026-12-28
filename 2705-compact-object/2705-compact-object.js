var compactObject = function(obj) {
    const dfs = (val) => {
        if (Array.isArray(val)) {
            const res = [];
            for (const item of val) {
                const v = dfs(item);
                if (v) res.push(v);
            }
            return res;
        }
        if (val !== null && typeof val === 'object') {
            const res = {};
            for (const key in val) {
                const v = dfs(val[key]);
                if (v) res[key] = v;
            }
            return res;
        }
        return val;
    };
    return dfs(obj);
};
