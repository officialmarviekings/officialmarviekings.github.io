import { initializeApp } from "https://www.gstatic.com/firebasejs/13.5.1/firebase-app.js";
import { getFirestore, collection, addDoc, query, where, onSnapshot, serverTimestamp } from "https://www.gstatic.com/firebasejs/13.5.1/firebase-firestore.js";

const firebaseConfig = {
  apiKey: "AIzaSyBJ0P8sZg6HvBDWM2nuywNL8O2UPfHOaJg",
  authDomain: "marvie-kings--site.firebaseapp.com",
  projectId: "marvie-kings--site",
  storageBucket: "marvie-kings--site.firebasestorage.app",
  messagingSenderId: "283712819020",
  appId: "1:283712819020:web:9da2a2641c48a23bad89e9"
};

const db = getFirestore(initializeApp(firebaseConfig));
const box = document.getElementById("comments");
const post = location.pathname;

function esc(s) {
  return String(s || "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}

if (box) {
  box.innerHTML = `
    <h2 style="font-family:'Marcellus',serif;font-weight:400;font-size:36px;margin:54px 0 8px">Comments</h2>
    <p style="color:#C3CBD3">Join the conversation. Be kind, be honest.</p>
    <form id="commentForm" style="margin:24px 0 34px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:24px;padding:24px">
      <input id="commentName" required maxlength="60" placeholder="Your name" style="width:100%;padding:14px 16px;border-radius:14px;border:1px solid rgba(255,255,255,.2);font:inherit;background:#fff;color:#1D232B;margin-bottom:12px">
      <input id="commentTrap" tabindex="-1" autocomplete="off" style="display:none">
      <textarea id="commentText" required maxlength="1000" placeholder="Write your comment..." style="width:100%;min-height:110px;padding:14px 16px;border-radius:14px;border:1px solid rgba(255,255,255,.2);font:inherit;background:#fff;color:#1D232B"></textarea>
      <button type="submit" style="margin-top:16px;background:#C8F135;color:#15191F;border:0;border-radius:999px;padding:14px 26px;font:inherit;font-weight:800;cursor:pointer">Post Comment</button>
      <p id="commentMsg" style="margin-top:12px;color:#C8F135;font-weight:700"></p>
    </form>
    <div id="commentList"><p style="color:#C3CBD3">Loading comments...</p></div>
  `;

  const form = document.getElementById("commentForm");
  const msg = document.getElementById("commentMsg");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    if (document.getElementById("commentTrap").value) return;
    msg.textContent = "Posting...";
    try {
      await addDoc(collection(db, "comments"), {
        post: post,
        name: document.getElementById("commentName").value.trim(),
        details: document.getElementById("commentText").value.trim(),
        status: "Published",
        createdAt: serverTimestamp()
      });
      form.reset();
      msg.textContent = "Comment posted.";
    } catch (error) {
      msg.textContent = "Comment no post. Try again.";
    }
  });

  const q = query(collection(db, "comments"), where("post", "==", post));
  onSnapshot(q, (snap) => {
    const list = document.getElementById("commentList");
    if (snap.empty) {
      list.innerHTML = '<p style="color:#C3CBD3">No comments yet. Be the first.</p>';
      return;
    }
    const items = [];
    snap.forEach(item => items.push(item.data()));
    items.sort((a, b) => (a.createdAt?.seconds || 0) - (b.createdAt?.seconds || 0));
    list.innerHTML = items.map(d => `
      <article style="background:#F6F1E7;color:#1D232B;border-radius:20px;padding:22px;margin:14px 0">
        <strong>${esc(d.name)}</strong>
        <p style="color:#4B5563;white-space:pre-wrap;margin-top:6px">${esc(d.details)}</p>
      </article>
    `).join("");
  });
}
