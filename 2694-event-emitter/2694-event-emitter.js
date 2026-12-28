class EventEmitter {
    constructor() { this.events = new Map(); }
    subscribe(eventName, callback) {
        if (!this.events.has(eventName)) this.events.set(eventName, []);
        const list = this.events.get(eventName);
        list.push(callback);
        return {
            unsubscribe: () => {
                const i = list.indexOf(callback);
                if (i !== -1) list.splice(i, 1);
            }
        };
    }
    emit(eventName, args = []) {
        const list = this.events.get(eventName) || [];
        return list.map(cb => cb(...args));
    }
}
