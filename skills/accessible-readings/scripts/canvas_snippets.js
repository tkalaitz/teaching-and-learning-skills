// Run these in the instructor's signed-in Canvas tab (the browser's JavaScript console, or the
// built-in browser's javascript tool). Same-origin fetch, so no token is needed except for writes.
// Replace COURSE with the course number from the URL: /courses/COURSE
const COURSE = 'COURSE';

// --- Writes need the CSRF token from the cookie ---
const tok = decodeURIComponent(document.cookie.split('; ').find(c => c.startsWith('_csrf_token=')).split('=').slice(1).join('='));
const H = {'Content-Type':'application/json', Accept:'application/json', 'X-CSRF-Token': tok};
const J = {headers:{Accept:'application/json'}};

// --- 1. Verify an upload by name and size ---
// const files = await (await fetch(`/api/v1/courses/${COURSE}/files?search_term=Author`, J)).json();
// files.map(f => [f.id, f.display_name, f.size])    // compare with the PDF on disk (ls -l)

// --- 2. Wrap a citation in a Canvas file link (match exactly once, or stop) ---
const fileLink = (id, filename, inner) =>
  `<a class="instructure_file_link instructure_scribd_file inline_disabled" href="/courses/${COURSE}/files/${id}?wrap=1" target="_blank" rel="noopener" title="${filename.replace(/&/g,'&amp;')}" data-api-endpoint="https://CANVAS_HOST/api/v1/courses/${COURSE}/files/${id}" data-api-returntype="File">${inner}</a>`;
// Replace CANVAS_HOST with your school's Canvas host name.
const edit = async (slug, oldHtml, newHtml) => {
  const g = await (await fetch(`/api/v1/courses/${COURSE}/pages/${slug}`, J)).json();
  const n = g.body.split(oldHtml).length - 1;
  if (n !== 1) return 'match ' + n;                 // 0 or 2+ matches: do not write
  const r = await fetch(`/api/v1/courses/${COURSE}/pages/${slug}`, {method:'PUT', headers:H,
    body: JSON.stringify({wiki_page:{body: g.body.replace(oldHtml, () => newHtml)}})});
  return r.status;                                   // 200 = saved
};
// Example: await edit('readinglist', citationHtml, fileLink(ID, FILENAME, citationHtml));

// --- 3. Module: list items, delete an old web-link item, add a File item ---
// const items = await (await fetch(`/api/v1/courses/${COURSE}/modules/MODULE/items?per_page=50`, J)).json();
// await fetch(`/api/v1/courses/${COURSE}/modules/MODULE/items/OLD_ITEM_ID`, {method:'DELETE', headers:H});
// await fetch(`/api/v1/courses/${COURSE}/modules/MODULE/items`, {method:'POST', headers:H,
//   body: JSON.stringify({module_item:{title:'Author (Year), Title (accessible PDF)', type:'File', content_id:ID, position:3, indent:1}})});
// A SubHeader: {type:'SubHeader', title:'Readings & Resources', position:2}
// Never create a SubHeader with a file title: pass the right `type`.
