import Temporal from '../index'


const isNative = Temporal.Now.instant.toString().includes('[native code]')
console.log('Temporal source:', isNative ? 'native' : 'polyfill')
console.log('Now (plain):', Temporal.Now.plainDateTimeISO().toString())
console.log('Now (zoned):', Temporal.Now.zonedDateTimeISO().toString())
console.log('2026-12-13 + 1 month:', Temporal.PlainDate.from('2026-12-13').add({ months: 1 }).toString())