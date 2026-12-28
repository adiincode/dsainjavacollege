var TimeLimitedCache = function() {
    this.map = new Map();
};
TimeLimitedCache.prototype.set = function(key, value, duration) {
    const exists = this.map.has(key);
    if (exists) clearTimeout(this.map.get(key).id);
    const id = setTimeout(() => this.map.delete(key), duration);
    this.map.set(key, {value, id});
    return exists;
};
TimeLimitedCache.prototype.get = function(key) {
    return this.map.has(key) ? this.map.get(key).value : -1;
};
TimeLimitedCache.prototype.count = function() {
    return this.map.size;
};
