
import { create } from "zustand";

const useReconStore = create((set) => ({
  question: "",
  setQuestion: (question) => set({ question }),
}));

export default useReconStore;
