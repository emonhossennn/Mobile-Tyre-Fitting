import {defineConfig} from 'vite';
export default defineConfig({build:{outDir:'../static/tee4tyre',emptyOutDir:false,lib:{entry:'src.jsx',formats:['es'],fileName:()=> 'enquiry.js'}}});
