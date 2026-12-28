var timeLimit = function(fn, t) {
    return async function(...args) {
        return new Promise((resolve, reject) => {
            const id = setTimeout(() => reject("Time Limit Exceeded"), t);
            fn(...args).then(res => { clearTimeout(id); resolve(res); }, err => { clearTimeout(id); reject(err); });
        });
    };
};
