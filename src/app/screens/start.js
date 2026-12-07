/* First page markup, independent of questionnaire content. */
(function (root) {
"use strict";
const screens = root.QuestionnaireScreens = root.QuestionnaireScreens || {};
screens.start = function ({label, btn, deviceControls="", canContinue=false}) {
 return '<section class="card"><p>'+label("intro")+'</p><p class="muted">'+label("privacy")+'</p>'+(canContinue?btn("continueDevice","deviceContinue","primary")+btn("start","new"):btn("start","start","primary"))+deviceControls+'</section>';
};
})(globalThis);
