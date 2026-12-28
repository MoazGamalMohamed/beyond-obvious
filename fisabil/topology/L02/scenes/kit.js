// kit.js: Lecture 2's logic chain; its arrows are in engine/arrows.js, everything else in engine/kit.js
import { setChain } from 'kit'; import { A } from 'board';
export * from 'kit'; export * from 'arrows';
setChain([A`قفزة بلا نظام`, A`الأمواج لا تكفي`, A`طاقة الدوّامة`, A`متى تكفي الحرارة؟`, A`خطّ واحد`, A`في الموصل الفائق`]);
