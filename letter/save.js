import { initializeApp } from 'https://www.gstatic.com/firebasejs/13.4.0/firebase-app.js';
import { getFirestore, collection, addDoc, serverTimestamp } from 'https://www.gstatic.com/firebasejs/13.4.0/firebase-firestore.js';

// Public web config: it only names the project. firestore.rules decides what a visitor may do (add a letter, nothing else).
const app = initializeApp({
  apiKey: 'AIzaSyDHVri6qTUqm1SJMsV9Q-HsJZC16OOACZA',
  authDomain: 'naryn-kids-letters.firebaseapp.com',
  projectId: 'naryn-kids-letters',
  appId: '1:184101934394:web:b368264da9b2b14cbfec03',
});
const db = getFirestore(app);

export function saveLetter(letter) {
  const write = addDoc(collection(db, 'letters'), { ...letter, createdAt: serverTimestamp() });
  // Offline, Firestore queues the write and never rejects; fail after 15 s so the kid sees the copy fallback.
  const timeout = new Promise((_, reject) => setTimeout(() => reject(new Error('timeout')), 15000));
  return Promise.race([write, timeout]);
}
