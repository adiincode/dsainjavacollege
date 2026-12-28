var promiseAll = function(functions) {
    return new Promise((resolve, reject) => {
        const res = new Array(functions.length);
        let done = 0;
        if (functions.length === 0) resolve(res);
        functions.forEach((fn, i) => {
            fn().then(val => {
                res[i] = val;
                if (++done === functions.length) resolve(res);
            }, reject);
        });
    });
};
