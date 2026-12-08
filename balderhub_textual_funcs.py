"""مولّد تلقائياً — مكتبة balderhub_textual لـ APL.

مكتبة balderhub للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية balderhub، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BALDERHUB_TEXTUAL_FUNCS = {
    "بالديرهوب_تيكستوال_ليب_سيناريو_فيتوريس_اب_فيتور_اب_فيتور": "balderhub.textual.lib.scenario_features.app_feature.AppFeature",
    "بالديرهوب_تيكستوال_ليب_سيناريو_فيتوريس_اب_فيتور_اب_فيتور_جلب_اب": "balderhub.textual.lib.scenario_features.app_feature.AppFeature.get_app",
    "بالديرهوب_تيكستوال_ليب_سيناريو_فيتوريس_تيكستوال_باج_تيكستوال_باج": "balderhub.textual.lib.scenario_features.textual_page.TextualPage",
    "بالديرهوب_تيكستوال_ليب_سيناريو_فيتوريس_تيكستوال_باج_تيكستوال_باج_انتظار_تيل_ابليكابل": "balderhub.textual.lib.scenario_features.textual_page.TextualPage.wait_till_applicable",
    "بالديرهوب_تيكستوال_ليب_سيناريو_فيتوريس_تيكستوال_باج_تيكستوال_باج_هل_ابليكابل": "balderhub.textual.lib.scenario_features.textual_page.TextualPage.is_applicable",
    "بالديرهوب_تيكستوال_ليب_سيناريو_فيتوريس_تيكستوال_كونترول_فيتور_تيكستوال_كونترول_فيتور": "balderhub.textual.lib.scenario_features.textual_control_feature.TextualControlFeature",
    "بالديرهوب_تيكستوال_ليب_سيناريو_فيتوريس_تيكستوال_كونترول_فيتور_تيكستوال_كونترول_فيتور_إنشاء": "balderhub.textual.lib.scenario_features.textual_control_feature.TextualControlFeature.create",
    "بالديرهوب_تيكستوال_ليب_وتيلس_دريفيرس_تيكستوال_دريفير_كلاس_تيكستوال_دريفير_كلاس": "balderhub.textual.lib.utils.drivers.textual_driver_class.TextualDriverClass",
    "بالديرهوب_تيكستوال_ليب_وتيلس_دريفيرس_تيكستوال_دريفير_كلاس_تيكستوال_دريفير_كلاس_بريس": "balderhub.textual.lib.utils.drivers.textual_driver_class.TextualDriverClass.press",
    "بالديرهوب_تيكستوال_ليب_وتيلس_دريفيرس_تيكستوال_دريفير_كلاس_تيكستوال_دريفير_كلاس_جد_بريدج": "balderhub.textual.lib.utils.drivers.textual_driver_class.TextualDriverClass.find_bridge",
    "بالديرهوب_تيكستوال_ليب_وتيلس_دريفيرس_تيكستوال_دريفير_كلاس_تيكستوال_دريفير_كلاس_جد_بريدجيس": "balderhub.textual.lib.utils.drivers.textual_driver_class.TextualDriverClass.find_bridges",
    "بالديرهوب_تيكستوال_ليب_وتيلس_دريفيرس_تيكستوال_دريفير_كلاس_تيكستوال_دريفير_كلاس_جد_راو_يليمينت": "balderhub.textual.lib.utils.drivers.textual_driver_class.TextualDriverClass.find_raw_element",
    "بالديرهوب_تيكستوال_ليب_وتيلس_دريفيرس_تيكستوال_دريفير_كلاس_تيكستوال_دريفير_كلاس_جد_راو_يليمينتس": "balderhub.textual.lib.utils.drivers.textual_driver_class.TextualDriverClass.find_raw_elements",
    "بالديرهوب_تيكستوال_ليب_وتيلس_دريفيرس_تيكستوال_دريفير_كلاس_تيكستوال_دريفير_كلاس_جلب_بريدج_فور_راو_يليمينت": "balderhub.textual.lib.utils.drivers.textual_driver_class.TextualDriverClass.get_bridge_for_raw_element",
    "بالديرهوب_تيكستوال_ليب_وتيلس_دريفيرس_تيكستوال_دريفير_كلاس_تيكستوال_دريفير_كلاس_كليك": "balderhub.textual.lib.utils.drivers.textual_driver_class.TextualDriverClass.click",
    "بالديرهوب_تيكستوال_ليب_وتيلس_دريفيرس_تيكستوال_دريفير_كلاس_تيكستوال_دريفير_كلاس_كويت": "balderhub.textual.lib.utils.drivers.textual_driver_class.TextualDriverClass.quit",
    "بالديرهوب_تيكستوال_ليب_وتيلس_سيليكتور_سيليكتور": "balderhub.textual.lib.utils.selector.Selector",
    "بالديرهوب_تيكستوال_ليب_وتيلس_سيليكتور_سيليكتور_إلى_تيكستوال_نص": "balderhub.textual.lib.utils.selector.Selector.to_textual_string",
    "بالديرهوب_تيكستوال_ليب_وتيلس_سيليكتور_سيليكتور_حسب_تاج": "balderhub.textual.lib.utils.selector.Selector.by_tag",
    "بالديرهوب_تيكستوال_ليب_وتيلس_سيليكتور_سيليكتور_حسب_كلاس": "balderhub.textual.lib.utils.selector.Selector.by_class",
    "بالديرهوب_تيكستوال_ليب_وتيلس_سيليكتور_سيليكتور_حسب_يد": "balderhub.textual.lib.utils.selector.Selector.by_id",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_تيكستوال_يليمينت_تيكستوال_يليمينت": "balderhub.textual.lib.utils.components.textual_element.TextualElement",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_تيكستوال_يليمينت_تيكستوال_يليمينت_حسب_راو_يليمينت": "balderhub.textual.lib.utils.components.textual_element.TextualElement.by_raw_element",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_تيكستوال_يليمينت_تيكستوال_يليمينت_حسب_سيليكتور": "balderhub.textual.lib.utils.components.textual_element.TextualElement.by_selector",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_تيكستوال_يليمينت_تيكستوال_يليمينت_هل_فيسيبل": "balderhub.textual.lib.utils.components.textual_element.TextualElement.is_visible",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_تيكستوال_يليمينت_تيكستوال_يليمينت_يكسيستس": "balderhub.textual.lib.utils.components.textual_element.TextualElement.exists",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_بروجريس_بار_بروجريس_بار": "balderhub.textual.lib.utils.components.widgets.progress_bar.ProgressBar",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_بلاسيهولدير_بلاسيهولدير": "balderhub.textual.lib.utils.components.widgets.placeholder.Placeholder",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_بوتون_بوتون": "balderhub.textual.lib.utils.components.widgets.button.Button",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_بوتون_بوتون_كليك": "balderhub.textual.lib.utils.components.widgets.button.Button.click",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_بوتون_بوتون_هل_كليكابل": "balderhub.textual.lib.utils.components.widgets.button.Button.is_clickable",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_بيانات_تابل_بيانات_تابل": "balderhub.textual.lib.utils.components.widgets.data_table.DataTable",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_تابس_تابس": "balderhub.textual.lib.utils.components.widgets.tabs.Tabs",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_تري_تري": "balderhub.textual.lib.utils.components.widgets.tree.Tree",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_تشيكبوكس_تشيكبوكس": "balderhub.textual.lib.utils.components.widgets.checkbox.Checkbox",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_خيار_قائمة_خيار_قائمة": "balderhub.textual.lib.utils.components.widgets.option_list.OptionList",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_ديجيتس_ديجيتس": "balderhub.textual.lib.utils.components.widgets.digits.Digits",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_ديجيتس_ديجيتس_جلب_قيمة": "balderhub.textual.lib.utils.components.widgets.digits.Digits.get_value",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_ديريكتوري_تري_ديريكتوري_تري": "balderhub.textual.lib.utils.components.widgets.directory_tree.DirectoryTree",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_راديو_بوتون_راديو_بوتون": "balderhub.textual.lib.utils.components.widgets.radio_button.RadioButton",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_رول_رول": "balderhub.textual.lib.utils.components.widgets.rule.Rule",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_ستاتيك_ستاتيك": "balderhub.textual.lib.utils.components.widgets.static.Static",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_سجل_سجل": "balderhub.textual.lib.utils.components.widgets.log.Log",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_سويتش_سويتش": "balderhub.textual.lib.utils.components.widgets.switch.Switch",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_سيليكت_سيليكت": "balderhub.textual.lib.utils.components.widgets.select.Select",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_فوتير_فوتير": "balderhub.textual.lib.utils.components.widgets.footer.Footer",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_قائمة_عنصر_قائمة_عنصر": "balderhub.textual.lib.utils.components.widgets.list_item.ListItem",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_كونتينيرس_تابيد_كونتينت_تابيد_كونتينت": "balderhub.textual.lib.utils.components.widgets.containers.tabbed_content.TabbedContent",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_كونتينيرس_راديو_ضبط_راديو_ضبط": "balderhub.textual.lib.utils.components.widgets.containers.radio_set.RadioSet",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_كونتينيرس_سيليكتيون_قائمة_سيليكتيون_قائمة": "balderhub.textual.lib.utils.components.widgets.containers.selection_list.SelectionList",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_كونتينيرس_قائمة_عرض_قائمة_عرض": "balderhub.textual.lib.utils.components.widgets.containers.list_view.ListView",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_كونتينيرس_كولابسيبل_كولابسيبل": "balderhub.textual.lib.utils.components.widgets.containers.collapsible.Collapsible",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_كونتينيرس_كونتينت_سويتشير_كونتينت_سويتشير": "balderhub.textual.lib.utils.components.widgets.containers.content_switcher.ContentSwitcher",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_لابيل_لابيل": "balderhub.textual.lib.utils.components.widgets.label.Label",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_لودينج_ينديكاتور_لودينج_ينديكاتور": "balderhub.textual.lib.utils.components.widgets.loading_indicator.LoadingIndicator",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_نص_اري_نص_اري": "balderhub.textual.lib.utils.components.widgets.text_area.TextArea",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_هيدير_هيدير": "balderhub.textual.lib.utils.components.widgets.header.Header",
    "بالديرهوب_تيكستوال_ليب_وتيلس_كومبونينتس_ويدجيتس_ينبوت_ينبوت": "balderhub.textual.lib.utils.components.widgets.input.Input",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_بارتلي_ريدينتيفيابل_يليمينت_بريدج_تيكستوال_بارتلي_ريدينتيفيابل_يليمينت_بريدج": "balderhub.textual.lib.utils.element_bridges.textual_partly_reidentifiable_element_bridge.TextualPartlyReidentifiableElementBridge",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_بارتلي_ريدينتيفيابل_يليمينت_بريدج_تيكستوال_بارتلي_ريدينتيفيابل_يليمينت_بريدج_جد_بريدج": "balderhub.textual.lib.utils.element_bridges.textual_partly_reidentifiable_element_bridge.TextualPartlyReidentifiableElementBridge.find_bridge",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_بارتلي_ريدينتيفيابل_يليمينت_بريدج_تيكستوال_بارتلي_ريدينتيفيابل_يليمينت_بريدج_ري_يدينتيفي_راو_يليمينت": "balderhub.textual.lib.utils.element_bridges.textual_partly_reidentifiable_element_bridge.TextualPartlyReidentifiableElementBridge.re_identify_raw_element",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_بارتلي_ريدينتيفيابل_يليمينت_بريدج_تيكستوال_بارتلي_ريدينتيفيابل_يليمينت_بريدج_يكسيستس": "balderhub.textual.lib.utils.element_bridges.textual_partly_reidentifiable_element_bridge.TextualPartlyReidentifiableElementBridge.exists",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_فولي_ريدينتيفيابل_يليمينت_بريدج_تيكستوال_فولي_ريدينتيفيابل_يليمينت_بريدج": "balderhub.textual.lib.utils.element_bridges.textual_fully_reidentifiable_element_bridge.TextualFullyReidentifiableElementBridge",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_فولي_ريدينتيفيابل_يليمينت_بريدج_تيكستوال_فولي_ريدينتيفيابل_يليمينت_بريدج_جد_بريدج": "balderhub.textual.lib.utils.element_bridges.textual_fully_reidentifiable_element_bridge.TextualFullyReidentifiableElementBridge.find_bridge",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_فولي_ريدينتيفيابل_يليمينت_بريدج_تيكستوال_فولي_ريدينتيفيابل_يليمينت_بريدج_ري_يدينتيفي_راو_يليمينت": "balderhub.textual.lib.utils.element_bridges.textual_fully_reidentifiable_element_bridge.TextualFullyReidentifiableElementBridge.re_identify_raw_element",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_فولي_ريدينتيفيابل_يليمينت_بريدج_تيكستوال_فولي_ريدينتيفيابل_يليمينت_بريدج_يكسيستس": "balderhub.textual.lib.utils.element_bridges.textual_fully_reidentifiable_element_bridge.TextualFullyReidentifiableElementBridge.exists",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_نوت_ريدينتيفيابل_يليمينت_بريدج_تيكستوال_نوت_ريدينتيفيابل_يليمينت_بريدج": "balderhub.textual.lib.utils.element_bridges.textual_not_reidentifiable_element_bridge.TextualNotReidentifiableElementBridge",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_نوت_ريدينتيفيابل_يليمينت_بريدج_تيكستوال_نوت_ريدينتيفيابل_يليمينت_بريدج_جد_بريدج": "balderhub.textual.lib.utils.element_bridges.textual_not_reidentifiable_element_bridge.TextualNotReidentifiableElementBridge.find_bridge",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_نوت_ريدينتيفيابل_يليمينت_بريدج_تيكستوال_نوت_ريدينتيفيابل_يليمينت_بريدج_يكسيستس": "balderhub.textual.lib.utils.element_bridges.textual_not_reidentifiable_element_bridge.TextualNotReidentifiableElementBridge.exists",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_امسح": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.clear",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_جد_بريدج": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.find_bridge",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_جد_بريدجيس": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.find_bridges",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_جد_راو_يليمينت": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.find_raw_element",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_جد_راو_يليمينتس": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.find_raw_elements",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_جلب_ريكت": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.get_rect",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_جلب_نص_كونتينت": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.get_text_content",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_سكرول_إلى_بيجينينج": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.scroll_to_beginning",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_سكرول_إلى_نهاية": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.scroll_to_end",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_سكرول_فور": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.scroll_for",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_سيليكت_حسب_خيار_فهرس": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.select_by_option_index",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_سيليكت_حسب_خيار_قيمة": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.select_by_option_value",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_سيليكت_حسب_نص": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.select_by_text",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_سيند_مفاتيح": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.send_keys",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_كليك": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.click",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_هل_ديسابليد": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.is_disabled",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_هل_سيليكتيد": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.is_selected",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_هل_فيسيبل": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.is_visible",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_هل_كليكابل": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.is_clickable",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_تيكستوال_يليمينت_بريدج_يكسيستس": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TextualElementBridge.exists",
    "بالديرهوب_جوي_ليب_سيناريو_فيتوريس_باج_فيتور_باج_فيتور": "balderhub.gui.lib.scenario_features.page_feature.PageFeature",
    "بالديرهوب_جوي_ليب_سيناريو_فيتوريس_باج_فيتور_باج_فيتور_انتظار_فور_باج": "balderhub.gui.lib.scenario_features.page_feature.PageFeature.wait_for_page",
    "بالديرهوب_جوي_ليب_سيناريو_فيتوريس_باج_فيتور_باج_فيتور_هل_ابليكابل": "balderhub.gui.lib.scenario_features.page_feature.PageFeature.is_applicable",
    "بالديرهوب_جوي_ليب_وتيلس_أساس_سيليكتور_أساس_سيليكتور": "balderhub.gui.lib.utils.base_selector.BaseSelector",
    "بالديرهوب_جوي_ليب_وتيلس_أساس_سيليكتور_أساس_سيليكتور_ترانسلات_إلى": "balderhub.gui.lib.utils.base_selector.BaseSelector.translate_to",
    "بالديرهوب_جوي_ليب_وتيلس_كومبونينتس_مجرد_يليمينت_مجرد_يليمينت": "balderhub.gui.lib.utils.components.abstract_element.AbstractElement",
    "بالديرهوب_جوي_ليب_وتيلس_كومبونينتس_مجرد_يليمينت_مجرد_يليمينت_انتظار_إلى_بي_ريموفيد_فور": "balderhub.gui.lib.utils.components.abstract_element.AbstractElement.wait_to_be_removed_for",
    "بالديرهوب_جوي_ليب_وتيلس_كومبونينتس_مجرد_يليمينت_مجرد_يليمينت_انتظار_إلى_يكسيست_فور": "balderhub.gui.lib.utils.components.abstract_element.AbstractElement.wait_to_exist_for",
    "بالديرهوب_جوي_ليب_وتيلس_كومبونينتس_مجرد_يليمينت_مجرد_يليمينت_واس_ريموفيد_ويثين": "balderhub.gui.lib.utils.components.abstract_element.AbstractElement.was_removed_within",
    "بالديرهوب_جوي_ليب_وتيلس_كومبونينتس_مجرد_يليمينت_مجرد_يليمينت_يكسيستس": "balderhub.gui.lib.utils.components.abstract_element.AbstractElement.exists",
    "بالديرهوب_جوي_ليب_وتيلس_كومبونينتس_مجرد_يليمينت_مجرد_يليمينت_يكسيستس_ويثين": "balderhub.gui.lib.utils.components.abstract_element.AbstractElement.exists_within",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_باجيناتيد_كونتينير_ميكسين_باجيناتيد_كونتينير_ميكسين": "balderhub.gui.lib.utils.mixins.paginated_container_mixin.PaginatedContainerMixin",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_باجيناتيد_كونتينير_ميكسين_باجيناتيد_كونتينير_ميكسين_جو_إلى_التالي_باج": "balderhub.gui.lib.utils.mixins.paginated_container_mixin.PaginatedContainerMixin.go_to_next_page",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_باجيناتيد_كونتينير_ميكسين_باجيناتيد_كونتينير_ميكسين_جو_إلى_باج": "balderhub.gui.lib.utils.mixins.paginated_container_mixin.PaginatedContainerMixin.go_to_page",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_باجيناتيد_كونتينير_ميكسين_باجيناتيد_كونتينير_ميكسين_جو_إلى_بريفياوس_باج": "balderhub.gui.lib.utils.mixins.paginated_container_mixin.PaginatedContainerMixin.go_to_previous_page",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_تو_حالة_تشيكبوكس_ميكسين_تو_حالة_تشيكبوكس_ميكسين": "balderhub.gui.lib.utils.mixins.two_state_checkbox_mixin.TwoStateCheckboxMixin",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_تو_حالة_تشيكبوكس_ميكسين_تو_حالة_تشيكبوكس_ميكسين_هل_تشيكيد": "balderhub.gui.lib.utils.mixins.two_state_checkbox_mixin.TwoStateCheckboxMixin.is_checked",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_تيبيبل_ميكسين_تيبيبل_ميكسين": "balderhub.gui.lib.utils.mixins.typeable_mixin.TypeableMixin",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_تيبيبل_ميكسين_تيبيبل_ميكسين_نوع_نص": "balderhub.gui.lib.utils.mixins.typeable_mixin.TypeableMixin.type_text",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_ريكتانجل_ميكسين_ريكتانجل_ميكسين": "balderhub.gui.lib.utils.mixins.rectangle_mixin.RectangleMixin",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_سكرولابل_ميكسين_سكرولابل_ميكسين": "balderhub.gui.lib.utils.mixins.scrollable_mixin.ScrollableMixin",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_سكرولابل_ميكسين_سكرولابل_ميكسين_سكرول_إلى_بيجينينج": "balderhub.gui.lib.utils.mixins.scrollable_mixin.ScrollableMixin.scroll_to_beginning",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_سكرولابل_ميكسين_سكرولابل_ميكسين_سكرول_إلى_نهاية": "balderhub.gui.lib.utils.mixins.scrollable_mixin.ScrollableMixin.scroll_to_end",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_سكرولابل_ميكسين_سكرولابل_ميكسين_سكرول_ونك_باكوارد": "balderhub.gui.lib.utils.mixins.scrollable_mixin.ScrollableMixin.scroll_once_backward",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_سكرولابل_ميكسين_سكرولابل_ميكسين_سكرول_ونك_فوروارد": "balderhub.gui.lib.utils.mixins.scrollable_mixin.ScrollableMixin.scroll_once_forward",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_سيركل_ميكسين_سيركل_ميكسين": "balderhub.gui.lib.utils.mixins.circle_mixin.CircleMixin",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_سيليكت_حسب_فهرس_ميكسين_سيليكت_حسب_فهرس_ميكسين": "balderhub.gui.lib.utils.mixins.select_by_index_mixin.SelectByIndexMixin",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_سيليكت_حسب_فهرس_ميكسين_سيليكت_حسب_فهرس_ميكسين_سيليكت_حسب_فهرس": "balderhub.gui.lib.utils.mixins.select_by_index_mixin.SelectByIndexMixin.select_by_index",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_سيليكت_حسب_فيسيبل_نص_ميكسين_سيليكت_حسب_فيسيبل_نص_ميكسين": "balderhub.gui.lib.utils.mixins.select_by_visible_text_mixin.SelectByVisibleTextMixin",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_سيليكت_حسب_فيسيبل_نص_ميكسين_سيليكت_حسب_فيسيبل_نص_ميكسين_سيليكت_حسب_نص": "balderhub.gui.lib.utils.mixins.select_by_visible_text_mixin.SelectByVisibleTextMixin.select_by_text",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_سيليكت_حسب_هيدين_قيمة_ميكسين_سيليكت_حسب_هيدين_قيمة_ميكسين": "balderhub.gui.lib.utils.mixins.select_by_hidden_value_mixin.SelectByHiddenValueMixin",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_سيليكت_حسب_هيدين_قيمة_ميكسين_سيليكت_حسب_هيدين_قيمة_ميكسين_سيليكت_حسب_قيمة": "balderhub.gui.lib.utils.mixins.select_by_hidden_value_mixin.SelectByHiddenValueMixin.select_by_value",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_فيسيبل_ميكسين_فيسيبل_ميكسين": "balderhub.gui.lib.utils.mixins.visible_mixin.VisibleMixin",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_فيسيبل_ميكسين_فيسيبل_ميكسين_انتظار_إلى_بي_فيسيبل_فور": "balderhub.gui.lib.utils.mixins.visible_mixin.VisibleMixin.wait_to_be_visible_for",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_فيسيبل_ميكسين_فيسيبل_ميكسين_انتظار_إلى_بي_هيدين_فور": "balderhub.gui.lib.utils.mixins.visible_mixin.VisibleMixin.wait_to_be_hidden_for",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_فيسيبل_ميكسين_فيسيبل_ميكسين_هل_فيسيبل": "balderhub.gui.lib.utils.mixins.visible_mixin.VisibleMixin.is_visible",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_فيسيبل_ميكسين_فيسيبل_ميكسين_هل_فيسيبل_ويثين": "balderhub.gui.lib.utils.mixins.visible_mixin.VisibleMixin.is_visible_within",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_فيسيبل_ميكسين_فيسيبل_ميكسين_واس_هيدين_ويثين": "balderhub.gui.lib.utils.mixins.visible_mixin.VisibleMixin.was_hidden_within",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_قائمة_كونتينير_ميكسين_قائمة_كونتينير_ميكسين": "balderhub.gui.lib.utils.mixins.list_container_mixin.ListContainerMixin",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_قائمة_كونتينير_ميكسين_قائمة_كونتينير_ميكسين_جلب_تشيلد_يليمينتس": "balderhub.gui.lib.utils.mixins.list_container_mixin.ListContainerMixin.get_child_elements",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_كليكابل_ميكسين_كليكابل_ميكسين": "balderhub.gui.lib.utils.mixins.clickable_mixin.ClickableMixin",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_كليكابل_ميكسين_كليكابل_ميكسين_انتظار_إلى_بي_كليكابل_فور": "balderhub.gui.lib.utils.mixins.clickable_mixin.ClickableMixin.wait_to_be_clickable_for",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_كليكابل_ميكسين_كليكابل_ميكسين_كليك": "balderhub.gui.lib.utils.mixins.clickable_mixin.ClickableMixin.click",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_كليكابل_ميكسين_كليكابل_ميكسين_هل_كليكابل": "balderhub.gui.lib.utils.mixins.clickable_mixin.ClickableMixin.is_clickable",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_كليكابل_ميكسين_كليكابل_ميكسين_هل_كليكابل_ويثين": "balderhub.gui.lib.utils.mixins.clickable_mixin.ClickableMixin.is_clickable_within",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_يملك_قيمة_ميكسين_يملك_قيمة_ميكسين": "balderhub.gui.lib.utils.mixins.has_value_mixin.HasValueMixin",
    "بالديرهوب_جوي_ليب_وتيلس_ميكسينس_يملك_قيمة_ميكسين_يملك_قيمة_ميكسين_جلب_قيمة": "balderhub.gui.lib.utils.mixins.has_value_mixin.HasValueMixin.get_value",
    "بالديرهوب_جويكونترول_ليب_سيناريو_فيتوريس_جوي_كونترول_فيتور_جوي_كونترول_فيتور": "balderhub.guicontrol.lib.scenario_features.gui_control_feature.GuiControlFeature",
    "بالديرهوب_جويكونترول_ليب_سيناريو_فيتوريس_جوي_كونترول_فيتور_جوي_كونترول_فيتور_إنشاء": "balderhub.guicontrol.lib.scenario_features.gui_control_feature.GuiControlFeature.create",
    "بالديرهوب_جويكونترول_ليب_سيناريو_فيتوريس_جوي_كونترول_فيتور_جوي_كونترول_فيتور_كويت": "balderhub.guicontrol.lib.scenario_features.gui_control_feature.GuiControlFeature.quit",
    "بالديرهوب_جويكونترول_ليب_وتيلس_دريفير_أساس_دريفير_كلاس_أساس_دريفير_كلاس": "balderhub.guicontrol.lib.utils.driver.base_driver_class.BaseDriverClass",
    "بالديرهوب_جويكونترول_ليب_وتيلس_دريفير_أساس_دريفير_كلاس_أساس_دريفير_كلاس_جد_بريدج": "balderhub.guicontrol.lib.utils.driver.base_driver_class.BaseDriverClass.find_bridge",
    "بالديرهوب_جويكونترول_ليب_وتيلس_دريفير_أساس_دريفير_كلاس_أساس_دريفير_كلاس_جد_بريدجيس": "balderhub.guicontrol.lib.utils.driver.base_driver_class.BaseDriverClass.find_bridges",
    "بالديرهوب_جويكونترول_ليب_وتيلس_دريفير_أساس_دريفير_كلاس_أساس_دريفير_كلاس_كويت": "balderhub.guicontrol.lib.utils.driver.base_driver_class.BaseDriverClass.quit",
    "بالديرهوب_جويكونترول_ليب_وتيلس_يليمينت_بريدجيس_أساس_يليمينت_بريدج_أساس_يليمينت_بريدج": "balderhub.guicontrol.lib.utils.element_bridges.base_element_bridge.BaseElementBridge",
    "بالديرهوب_ورل_ليب_سيناريو_فيتوريس_سيتيماب_إعداد_سيتيماب_إعداد": "balderhub.url.lib.scenario_features.sitemap_config.SitemapConfig",
    "بالديرهوب_ورل_ليب_سيناريو_فيتوريس_سيتيماب_إعداد_سيتيماب_إعداد_جلب_كل_ورلس": "balderhub.url.lib.scenario_features.sitemap_config.SitemapConfig.get_all_urls",
    "بالديرهوب_ورل_ليب_وتيلس_ورل_ورل": "balderhub.url.lib.utils.url.Url",
    "بالديرهوب_ورل_ليب_وتيلس_ورل_ورل_اس_نص": "balderhub.url.lib.utils.url.Url.as_string",
    "بالديرهوب_ورل_ليب_وتيلس_ورل_ورل_جلب_كويري_باراميتيرس": "balderhub.url.lib.utils.url.Url.get_query_parameters",
    "بالديرهوب_ورل_ليب_وتيلس_ورل_ورل_جلب_ورلبارس": "balderhub.url.lib.utils.url.Url.get_urlparse",
    "بالديرهوب_ورل_ليب_وتيلس_ورل_ورل_جلب_ونفيليد_باراميتيرس": "balderhub.url.lib.utils.url.Url.get_unfilled_parameters",
    "بالديرهوب_ورل_ليب_وتيلس_ورل_ورل_فيل_باراميتيرس": "balderhub.url.lib.utils.url.Url.fill_parameters",
    "بالديرهوب_ورل_ليب_وتيلس_ورل_ورل_كومبار": "balderhub.url.lib.utils.url.Url.compare",
    "بالديرهوب_ورل_ليب_وتيلس_ورل_ورل_هل_ستشيما": "balderhub.url.lib.utils.url.Url.is_schema",
    "بالديرهوب_ورل_ليب_وتيلس_ورل_ورل_يكستراكت_باراميتيرس": "balderhub.url.lib.utils.url.Url.extract_parameters",
}

BALDERHUB_TEXTUAL_CONSTS = {
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_بارتلي_ريدينتيفيابل_يليمينت_بريدج_TYPE_تشيكينج": "balderhub.textual.lib.utils.element_bridges.textual_partly_reidentifiable_element_bridge.TYPE_CHECKING",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_فولي_ريدينتيفيابل_يليمينت_بريدج_TYPE_تشيكينج": "balderhub.textual.lib.utils.element_bridges.textual_fully_reidentifiable_element_bridge.TYPE_CHECKING",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_نوت_ريدينتيفيابل_يليمينت_بريدج_TYPE_تشيكينج": "balderhub.textual.lib.utils.element_bridges.textual_not_reidentifiable_element_bridge.TYPE_CHECKING",
    "بالديرهوب_تيكستوال_ليب_وتيلس_يليمينت_بريدجيس_تيكستوال_يليمينت_بريدج_TYPE_تشيكينج": "balderhub.textual.lib.utils.element_bridges.textual_element_bridge.TYPE_CHECKING",
    "بالديرهوب_جويكونترول_ليب_وتيلس_دريفير_أساس_دريفير_كلاس_TYPE_تشيكينج": "balderhub.guicontrol.lib.utils.driver.base_driver_class.TYPE_CHECKING",
    "بالديرهوب_ورل_ليب_وتيلس_ورل_ورل_RE_باراميتير_ستاتيمينت": "balderhub.url.lib.utils.url.Url.RE_PARAMETER_STATEMENT",
}

IMPORT_MODULES = ['balderhub', 'balderhub.gui.lib.scenario_features.page_feature', 'balderhub.gui.lib.utils.base_selector', 'balderhub.gui.lib.utils.components.abstract_element', 'balderhub.gui.lib.utils.mixins.circle_mixin', 'balderhub.gui.lib.utils.mixins.clickable_mixin', 'balderhub.gui.lib.utils.mixins.has_value_mixin', 'balderhub.gui.lib.utils.mixins.list_container_mixin', 'balderhub.gui.lib.utils.mixins.paginated_container_mixin', 'balderhub.gui.lib.utils.mixins.rectangle_mixin', 'balderhub.gui.lib.utils.mixins.scrollable_mixin', 'balderhub.gui.lib.utils.mixins.select_by_hidden_value_mixin', 'balderhub.gui.lib.utils.mixins.select_by_index_mixin', 'balderhub.gui.lib.utils.mixins.select_by_visible_text_mixin', 'balderhub.gui.lib.utils.mixins.two_state_checkbox_mixin', 'balderhub.gui.lib.utils.mixins.typeable_mixin', 'balderhub.gui.lib.utils.mixins.visible_mixin', 'balderhub.guicontrol.lib.scenario_features.gui_control_feature', 'balderhub.guicontrol.lib.utils.driver.base_driver_class', 'balderhub.guicontrol.lib.utils.element_bridges.base_element_bridge', 'balderhub.textual.lib.scenario_features.app_feature', 'balderhub.textual.lib.scenario_features.textual_control_feature', 'balderhub.textual.lib.scenario_features.textual_page', 'balderhub.textual.lib.utils.components.textual_element', 'balderhub.textual.lib.utils.components.widgets.button', 'balderhub.textual.lib.utils.components.widgets.checkbox', 'balderhub.textual.lib.utils.components.widgets.containers.collapsible', 'balderhub.textual.lib.utils.components.widgets.containers.content_switcher', 'balderhub.textual.lib.utils.components.widgets.containers.list_view', 'balderhub.textual.lib.utils.components.widgets.containers.radio_set', 'balderhub.textual.lib.utils.components.widgets.containers.selection_list', 'balderhub.textual.lib.utils.components.widgets.containers.tabbed_content', 'balderhub.textual.lib.utils.components.widgets.data_table', 'balderhub.textual.lib.utils.components.widgets.digits', 'balderhub.textual.lib.utils.components.widgets.directory_tree', 'balderhub.textual.lib.utils.components.widgets.footer', 'balderhub.textual.lib.utils.components.widgets.header', 'balderhub.textual.lib.utils.components.widgets.input', 'balderhub.textual.lib.utils.components.widgets.label', 'balderhub.textual.lib.utils.components.widgets.list_item', 'balderhub.textual.lib.utils.components.widgets.loading_indicator', 'balderhub.textual.lib.utils.components.widgets.log', 'balderhub.textual.lib.utils.components.widgets.option_list', 'balderhub.textual.lib.utils.components.widgets.placeholder', 'balderhub.textual.lib.utils.components.widgets.progress_bar', 'balderhub.textual.lib.utils.components.widgets.radio_button', 'balderhub.textual.lib.utils.components.widgets.rule', 'balderhub.textual.lib.utils.components.widgets.select', 'balderhub.textual.lib.utils.components.widgets.static', 'balderhub.textual.lib.utils.components.widgets.switch', 'balderhub.textual.lib.utils.components.widgets.tabs', 'balderhub.textual.lib.utils.components.widgets.text_area', 'balderhub.textual.lib.utils.components.widgets.tree', 'balderhub.textual.lib.utils.drivers.textual_driver_class', 'balderhub.textual.lib.utils.element_bridges.textual_element_bridge', 'balderhub.textual.lib.utils.element_bridges.textual_fully_reidentifiable_element_bridge', 'balderhub.textual.lib.utils.element_bridges.textual_not_reidentifiable_element_bridge', 'balderhub.textual.lib.utils.element_bridges.textual_partly_reidentifiable_element_bridge', 'balderhub.textual.lib.utils.selector', 'balderhub.url.lib.scenario_features.sitemap_config', 'balderhub.url.lib.utils.url']
IMPORT_CHECK = r"(?<![\w.])(?:balderhub)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BALDERHUB_TEXTUAL_HELP = [
    "# balderhub_textual - مكتبة balderhub للغة APL",
]

_BALDERHUB_TEXTUAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _balderhub_textual_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BALDERHUB_TEXTUAL_CONSTS:
        return BALDERHUB_TEXTUAL_CONSTS[word]
    if word in BALDERHUB_TEXTUAL_FUNCS:
        return BALDERHUB_TEXTUAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BALDERHUB_TEXTUAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BALDERHUB_TEXTUAL_TOKEN.sub(_balderhub_textual_replace, text)
