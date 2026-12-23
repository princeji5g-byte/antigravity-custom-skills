---
name: firebase-spark-architect
description: "Production architecture for Google Cloud Firebase on Spark Free Tier: debounced writes, local caching, security rules, and zero-cost quotas."
---

# Firebase Spark Free Tier Architecture Skill

## 1. Spark Plan Quota Invariants ($0/mo Forever)
- **Daily Read Limit:** 50,000 document reads / day.
- **Daily Write Limit:** 20,000 document writes / day.
- **Rule 1:** NEVER poll Firestore in a `setInterval` or `requestAnimationFrame` loop.
- **Rule 2:** Cache down profile once on game boot (`localStorage` primary).
- **Rule 3:** Debounce profile saves: Only write to Firestore when exiting the garage, changing tuning, or finishing a race (3-second debounce safeguard).

## 2. Cloud Firestore Security Rules Standard
```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // Player profile: only own user UID can read and write
    match /user_profiles/{userId} {
      allow read, write: if request.auth != null && request.auth.uid == userId;
    }
    // Track leaderboard: public read, authenticated append-only create
    match /track_records/{recordId} {
      allow read: if request.auth != null;
      allow create: if request.auth != null;
      allow update, delete: if false;
    }
  }
}
```

## 3. Anonymous Authentication Setup
- Utilize `firebase.auth().signInAnonymously()` for zero-friction user onboarding.
- Local UID persists in IndexedDB across browser reboots.

