# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_3 as unit_0016c83a1c07
from harness._translated.units.packages.typert.protocol.src import json_value_63a19341c9 as unit_045cc2b91723
from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_7 as unit_0e7b8e6c438b
from harness._translated.units.packages.client.ui_primitives.src import Toast_module_c2d3e5e9fc as unit_1144eb5582b1
from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_a as unit_11a630c1f811
from harness._translated.units.apps.desktop.src import startup_error_a02ba205f5 as unit_11b2ad7b2a50
from harness._translated.units.apps.desktop.src.client import welcome_503b2fcb57 as unit_124bf96eefb1
from harness._translated.units.apps.desktop.src import microphone_permissions_a811bdd564 as unit_13922996df03
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_3 as unit_160d15c33710
from harness._translated.units.apps.desktop.src import locale_5a72da9f25 as unit_17fdcceac925
from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_6 as unit_18a5f6f2a156
from harness._translated.units.apps.desktop.src import welcome_api_12ff281a4a as unit_1fd6d5a33988
from harness._translated.units.apps.desktop.src import welcome_api_25c3099369 as unit_27b754acc311
from harness._translated.units.packages.client.ui_primitives.src import StateDot_module_ab49910b36 as unit_28ecc144d439
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_0 as unit_2d850822fe1e
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_d as unit_33c21925dadd
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_7 as unit_3cdd0762b0a2
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_5 as unit_407354bf54fd
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_4 as unit_428c4b5d13d2
from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_5 as unit_44c9e58930c8
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_c as unit_4b2ea7e94c91
from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_2 as unit_4b920c75d4e8
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_f as unit_4d0b791b4783
from harness._translated.units.apps.desktop.src import preload_welcome_43e08def35 as unit_4e3c375dbbcb
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_e as unit_51fbe2345311
from harness._translated.units.apps.desktop.src import update_error_0efadc67e5 as unit_548e0b0694cf
from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_f as unit_5782a712917a
from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_5 as unit_5d028e903010
from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_f as unit_6722b0d80339
from harness._translated.units.apps.desktop.src.client.WelcomePage_884aed1ea2.functions import part_6 as unit_740b8e740103
from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_3 as unit_76bf5468b647
from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_c as unit_7abfbabf4551
from harness._translated.units.packages.client.ui_theme.src.styles import gradient_shadow_text_a956c7e00b as unit_829bb147c568
from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_8 as unit_96dfa04f272c
from harness._translated.units.apps.desktop.src import locale_ecc346b0ab as unit_98dc5857e65f
from harness._translated.units.apps.desktop.src.client import welcome_0e30fd41d1 as unit_a277b91050d5
from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_b as unit_b266d8be5fbd
from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_1 as unit_b457f8ac08ad
from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_1 as unit_bbc2722293c7
from harness._translated.units.apps.desktop.src import main_8c27fa4022 as unit_bf130831ad61
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_9 as unit_c18252fdf5c8
from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_4 as unit_c20380890349
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_a as unit_c29b699827ba
from harness._translated.units.packages.client.ui_primitives.src import Toast_0c927e93b7 as unit_c4137e9840b3
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_2 as unit_c671534e8c34
from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_7 as unit_cde0abf33f19
from harness._translated.units.packages.client.ui_primitives.src import StateDot_948fa7521e as unit_cfe5237c6d36
from harness._translated.units.packages.client.ui_theme.src.styles import design_platform_c1ea88817d as unit_d4e95d6e4c29
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_8 as unit_d720db95867d
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_6 as unit_e0efbffcbf9d
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_b as unit_e40dee95250b
from harness._translated.units.apps.desktop.src import update_window_d2e8715292 as unit_e80c1e2c9e1c
from harness._translated.units.apps.desktop.src.client import welcome_517e1afd1c as unit_f09360b452b5
from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_d as unit_f1a2a2acaf48
from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_a as unit_f5fe2feceb55
from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_1 as unit_f9d988191924
from pcc_electron.runtime._program import _initialize as initialize_pcc_electron
from pcc_js.runtime._program import _initialize as initialize_pcc_js
from pcc_node_runtime.runtime._program import _initialize as initialize_pcc_node
from pcc_npm_clsx._program import _initialize as initialize_pcc_npm_clsx
from pcc_npm_react._program import _initialize as initialize_pcc_npm_react
from pcc_npm_react_dom._program import _initialize as initialize_pcc_npm_react_dom
from pcc_web.runtime._program import _initialize as initialize_pcc_web
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global_t2p_css_6e1c27d49ddac429509474c92f69398c_5fd9a1f690 = _Cell(value_1, True)
        state._global_roots.append(state.global_t2p_css_6e1c27d49ddac429509474c92f69398c_5fd9a1f690)
        value_2 = _roots.keep(None)
        state.global_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_304a69081e = _Cell(value_2, True)
        state._global_roots.append(state.global_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_304a69081e)
        value_3 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__8d5e032e66 = _Cell(value_3, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__8d5e032e66)
        value_4 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__751f6d79fe = _Cell(value_4, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__751f6d79fe)
        value_5 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__694600f072 = _Cell(value_5, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__694600f072)
        value_6 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__44ade8c41d = _Cell(value_6, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__44ade8c41d)
        value_7 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__dc3faaf52c = _Cell(value_7, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__dc3faaf52c)
        value_8 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__7aa78f62d5 = _Cell(value_8, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__7aa78f62d5)
        value_9 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__76e4a7f99a = _Cell(value_9, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__76e4a7f99a)
        value_10 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__e292df6d99 = _Cell(value_10, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__e292df6d99)
        value_11 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__4a55134aab = _Cell(value_11, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__4a55134aab)
        value_12 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__c34acc7fd9 = _Cell(value_12, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__c34acc7fd9)
        value_13 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__553e20d90c = _Cell(value_13, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__553e20d90c)
        value_14 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__2da0299459 = _Cell(value_14, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__2da0299459)
        value_15 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__20d351d994 = _Cell(value_15, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__20d351d994)
        value_16 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__d8e60ffc60 = _Cell(value_16, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__d8e60ffc60)
        value_17 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__5fb8c4aa1e = _Cell(value_17, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__5fb8c4aa1e)
        value_18 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__af1ddb3dc8 = _Cell(value_18, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__af1ddb3dc8)
        value_19 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__16eb787991 = _Cell(value_19, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__16eb787991)
        value_20 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__6492f60211 = _Cell(value_20, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__6492f60211)
        value_21 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__f2a5891add = _Cell(value_21, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__f2a5891add)
        value_22 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__bc974b611d = _Cell(value_22, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__bc974b611d)
        value_23 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__bfea6ede03 = _Cell(value_23, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__bfea6ede03)
        value_24 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__167c9d010f = _Cell(value_24, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__167c9d010f)
        value_25 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__2442618146 = _Cell(value_25, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__2442618146)
        value_26 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__863d40e7a5 = _Cell(value_26, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__863d40e7a5)
        value_27 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__304018d3d9 = _Cell(value_27, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__304018d3d9)
        value_28 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__6e865cd3c9 = _Cell(value_28, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__6e865cd3c9)
        value_29 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__b16f9f619a = _Cell(value_29, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__b16f9f619a)
        value_30 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__f4d8e29448 = _Cell(value_30, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__f4d8e29448)
        value_31 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__0a246ee558 = _Cell(value_31, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__0a246ee558)
        value_32 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__2b5b5ac72b = _Cell(value_32, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__2b5b5ac72b)
        value_33 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__ec27ab04b1 = _Cell(value_33, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__ec27ab04b1)
        value_34 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__b1bfb246ea = _Cell(value_34, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__b1bfb246ea)
        value_35 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__fc25422f93 = _Cell(value_35, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__fc25422f93)
        value_36 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__d4db703109 = _Cell(value_36, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__d4db703109)
        value_37 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__ebf0916070 = _Cell(value_37, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__ebf0916070)
        value_38 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__1a7dcbb2bd = _Cell(value_38, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__1a7dcbb2bd)
        value_39 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__fad99557ba = _Cell(value_39, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__fad99557ba)
        value_40 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__ec42a7e31a = _Cell(value_40, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__ec42a7e31a)
        value_41 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__4531c3e7ab = _Cell(value_41, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__4531c3e7ab)
        value_42 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__7a5effd066 = _Cell(value_42, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__7a5effd066)
        value_43 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__cc37cc76c3 = _Cell(value_43, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__cc37cc76c3)
        value_44 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__a51639dc22 = _Cell(value_44, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__a51639dc22)
        value_45 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__139dc34ba7 = _Cell(value_45, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__139dc34ba7)
        value_46 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__63476bbf64 = _Cell(value_46, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__63476bbf64)
        value_47 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__4d8ab6feb6 = _Cell(value_47, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__4d8ab6feb6)
        value_48 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__3f15ebe9ed = _Cell(value_48, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__3f15ebe9ed)
        value_49 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__f5806dfdbc = _Cell(value_49, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__f5806dfdbc)
        value_50 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__ad4bf54d6a = _Cell(value_50, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__ad4bf54d6a)
        value_51 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__e1a2c2b850 = _Cell(value_51, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__e1a2c2b850)
        value_52 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__8436eb402d = _Cell(value_52, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__8436eb402d)
        value_53 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__28263bc4af = _Cell(value_53, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__28263bc4af)
        value_54 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__0e2134373c = _Cell(value_54, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__0e2134373c)
        value_55 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__e426c613fc = _Cell(value_55, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__e426c613fc)
        value_56 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__1b97f350f4 = _Cell(value_56, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__1b97f350f4)
        value_57 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__cb6378fdef = _Cell(value_57, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__cb6378fdef)
        value_58 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__f372074b23 = _Cell(value_58, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__f372074b23)
        value_59 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__a372ea4c4b = _Cell(value_59, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__a372ea4c4b)
        value_60 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__eb73171b23 = _Cell(value_60, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__eb73171b23)
        value_61 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__4ae5917515 = _Cell(value_61, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__4ae5917515)
        value_62 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__8ea2b1e837 = _Cell(value_62, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__8ea2b1e837)
        value_63 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__926ab66a35 = _Cell(value_63, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__926ab66a35)
        value_64 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__e79422bd82 = _Cell(value_64, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__e79422bd82)
        value_65 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__4835a3cdd0 = _Cell(value_65, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__4835a3cdd0)
        value_66 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__8d50828ca4 = _Cell(value_66, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__8d50828ca4)
        value_67 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__2bb94e7889 = _Cell(value_67, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__2bb94e7889)
        value_68 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__2631e16973 = _Cell(value_68, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__2631e16973)
        value_69 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__f8e044c48b = _Cell(value_69, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__f8e044c48b)
        value_70 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__9d395b9714 = _Cell(value_70, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__9d395b9714)
        value_71 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__deae8b9c9f = _Cell(value_71, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__deae8b9c9f)
        value_72 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__efd586454b = _Cell(value_72, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__efd586454b)
        value_73 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__95a895f0f3 = _Cell(value_73, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__95a895f0f3)
        value_74 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__1638491f0d = _Cell(value_74, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__1638491f0d)
        value_75 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__cfe3273c79 = _Cell(value_75, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__cfe3273c79)
        value_76 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__b14d6e91c4 = _Cell(value_76, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__b14d6e91c4)
        value_77 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__0e9e1e96b0 = _Cell(value_77, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__0e9e1e96b0)
        value_78 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__cf1d547112 = _Cell(value_78, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__cf1d547112)
        value_79 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__4026dc45eb = _Cell(value_79, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__4026dc45eb)
        value_80 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__a2d10e20f4 = _Cell(value_80, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__a2d10e20f4)
        value_81 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__e30e75eb77 = _Cell(value_81, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__e30e75eb77)
        value_82 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__c6bbc5ff80 = _Cell(value_82, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__c6bbc5ff80)
        value_83 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__4c3e66582e = _Cell(value_83, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__4c3e66582e)
        value_84 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__38d27e92f7 = _Cell(value_84, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__38d27e92f7)
        value_85 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__1945759d7a = _Cell(value_85, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__1945759d7a)
        value_86 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__12e58151e6 = _Cell(value_86, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__12e58151e6)
        value_87 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__bd51bbdb05 = _Cell(value_87, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__bd51bbdb05)
        value_88 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__8e03c8c77d = _Cell(value_88, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__8e03c8c77d)
        value_89 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__185fb77996 = _Cell(value_89, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__185fb77996)
        value_90 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__8fcc292f66 = _Cell(value_90, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__8fcc292f66)
        value_91 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__172837f714 = _Cell(value_91, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__172837f714)
        value_92 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__ea9faeaa55 = _Cell(value_92, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__ea9faeaa55)
        value_93 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__377fc6d84f = _Cell(value_93, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__377fc6d84f)
        value_94 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__a2860d4513 = _Cell(value_94, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__a2860d4513)
        value_95 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__69b1c580b2 = _Cell(value_95, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__69b1c580b2)
        value_96 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__e14d9b2481 = _Cell(value_96, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__e14d9b2481)
        value_97 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__531aca1d38 = _Cell(value_97, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__531aca1d38)
        value_98 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__b584de9c18 = _Cell(value_98, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__b584de9c18)
        value_99 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__44326a9155 = _Cell(value_99, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__44326a9155)
        value_100 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__07f9def897 = _Cell(value_100, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__07f9def897)
        value_101 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__b963d51e53 = _Cell(value_101, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__b963d51e53)
        value_102 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__1e9d5c7708 = _Cell(value_102, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__1e9d5c7708)
        value_103 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__058e744feb = _Cell(value_103, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__058e744feb)
        value_104 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__daa54bd8f5 = _Cell(value_104, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__daa54bd8f5)
        value_105 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__4d7e6eeb19 = _Cell(value_105, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__4d7e6eeb19)
        value_106 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__9b8e15f6da = _Cell(value_106, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__9b8e15f6da)
        value_107 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__d6ad1c836a = _Cell(value_107, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__d6ad1c836a)
        value_108 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__d1137305f0 = _Cell(value_108, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__d1137305f0)
        value_109 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__1d838e0a9d = _Cell(value_109, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__1d838e0a9d)
        value_110 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__4684123a5e = _Cell(value_110, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__4684123a5e)
        value_111 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__169312e7ba = _Cell(value_111, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__169312e7ba)
        value_112 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__6dbac9b36d = _Cell(value_112, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__6dbac9b36d)
        value_113 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__8ecb89d60d = _Cell(value_113, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__8ecb89d60d)
        value_114 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__a1672a8567 = _Cell(value_114, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__a1672a8567)
        value_115 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__789b51b98b = _Cell(value_115, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__789b51b98b)
        value_116 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__e969d49082 = _Cell(value_116, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__e969d49082)
        value_117 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__1a95cd89c5 = _Cell(value_117, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__1a95cd89c5)
        value_118 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__e1b1892d5a = _Cell(value_118, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__e1b1892d5a)
        value_119 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__c889fb8bf5 = _Cell(value_119, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__c889fb8bf5)
        value_120 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__a137ce4188 = _Cell(value_120, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__a137ce4188)
        value_121 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__961c48cf21 = _Cell(value_121, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__961c48cf21)
        value_122 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__f69a49e1ec = _Cell(value_122, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__f69a49e1ec)
        value_123 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__398b7db74c = _Cell(value_123, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__398b7db74c)
        value_124 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__4dc7242755 = _Cell(value_124, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__4dc7242755)
        value_125 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__c470b2063b = _Cell(value_125, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__c470b2063b)
        value_126 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__0aac409748 = _Cell(value_126, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__0aac409748)
        value_127 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__b17f0dc586 = _Cell(value_127, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__b17f0dc586)
        value_128 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__cfa15e0b3a = _Cell(value_128, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__cfa15e0b3a)
        value_129 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__a6e35b2542 = _Cell(value_129, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__a6e35b2542)
        value_130 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__4c7bf99162 = _Cell(value_130, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__4c7bf99162)
        value_131 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__c1c7a7e72c = _Cell(value_131, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__c1c7a7e72c)
        value_132 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__80731718fe = _Cell(value_132, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__80731718fe)
        value_133 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__76de92ffa5 = _Cell(value_133, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__76de92ffa5)
        value_134 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__f8ef4021af = _Cell(value_134, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__f8ef4021af)
        value_135 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__079d646ac8 = _Cell(value_135, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__079d646ac8)
        value_136 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__0c0423e745 = _Cell(value_136, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__0c0423e745)
        value_137 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__ec76d2a5d6 = _Cell(value_137, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__ec76d2a5d6)
        value_138 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__a85d54bb6f = _Cell(value_138, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__a85d54bb6f)
        value_139 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__1dda8dcd31 = _Cell(value_139, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__1dda8dcd31)
        value_140 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__626a095b87 = _Cell(value_140, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__626a095b87)
        value_141 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__cd7b1a129b = _Cell(value_141, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__cd7b1a129b)
        value_142 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__c38f3a368c = _Cell(value_142, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__c38f3a368c)
        value_143 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__c4f3258ea6 = _Cell(value_143, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__c4f3258ea6)
        value_144 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__b17dd09e46 = _Cell(value_144, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__b17dd09e46)
        value_145 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__1a79db4438 = _Cell(value_145, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__1a79db4438)
        value_146 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__b55c59a9e8 = _Cell(value_146, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__b55c59a9e8)
        value_147 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__97722029df = _Cell(value_147, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__97722029df)
        value_148 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__48b7d5192b = _Cell(value_148, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__48b7d5192b)
        value_149 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__ac6cfd89d6 = _Cell(value_149, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__ac6cfd89d6)
        value_150 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__aafb6eed8f = _Cell(value_150, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__aafb6eed8f)
        value_151 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__0d6383442b = _Cell(value_151, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__0d6383442b)
        value_152 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__60794476ff = _Cell(value_152, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__60794476ff)
        value_153 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__45215d619a = _Cell(value_153, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__45215d619a)
        value_154 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__7b6d1e5d58 = _Cell(value_154, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__7b6d1e5d58)
        value_155 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__32e96fa558 = _Cell(value_155, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__32e96fa558)
        value_156 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__367215f407 = _Cell(value_156, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__367215f407)
        value_157 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__51e3135f3e = _Cell(value_157, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__51e3135f3e)
        value_158 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__ed6c0728ee = _Cell(value_158, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__ed6c0728ee)
        value_159 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__21e20b61dc = _Cell(value_159, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__21e20b61dc)
        value_160 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__0062b088d4 = _Cell(value_160, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__0062b088d4)
        value_161 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__0ca84e55eb = _Cell(value_161, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__0ca84e55eb)
        value_162 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__3264b16417 = _Cell(value_162, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__3264b16417)
        value_163 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__a4148431fe = _Cell(value_163, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__a4148431fe)
        value_164 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__d915bfe906 = _Cell(value_164, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__d915bfe906)
        value_165 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__f60ef7dc8c = _Cell(value_165, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__f60ef7dc8c)
        value_166 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__4a007072a2 = _Cell(value_166, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__4a007072a2)
        value_167 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__8709c435b6 = _Cell(value_167, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__8709c435b6)
        value_168 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__fe84a5cc35 = _Cell(value_168, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__fe84a5cc35)
        value_169 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__ffee7ef0d4 = _Cell(value_169, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__ffee7ef0d4)
        value_170 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__e4b77c46fd = _Cell(value_170, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__e4b77c46fd)
        value_171 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__746224ff8d = _Cell(value_171, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__746224ff8d)
        value_172 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__8c37d69832 = _Cell(value_172, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__8c37d69832)
        value_173 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__54ed7ebdd0 = _Cell(value_173, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__54ed7ebdd0)
        value_174 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__56620cdefb = _Cell(value_174, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__56620cdefb)
        value_175 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__727d8e958e = _Cell(value_175, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__727d8e958e)
        value_176 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__5f6df813de = _Cell(value_176, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__5f6df813de)
        value_177 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__487e54c266 = _Cell(value_177, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__487e54c266)
        value_178 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__529d57dd8b = _Cell(value_178, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__529d57dd8b)
        value_179 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__e71b66be7e = _Cell(value_179, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__e71b66be7e)
        value_180 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__8993ddc4d9 = _Cell(value_180, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__8993ddc4d9)
        value_181 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__34e329ad8c = _Cell(value_181, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__34e329ad8c)
        value_182 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__d4a998ad62 = _Cell(value_182, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__d4a998ad62)
        value_183 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__8f202da2b8 = _Cell(value_183, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__8f202da2b8)
        value_184 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__9dacbe50b5 = _Cell(value_184, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__9dacbe50b5)
        value_185 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__6615da1c49 = _Cell(value_185, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__6615da1c49)
        value_186 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__88bb6cddc3 = _Cell(value_186, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__88bb6cddc3)
        value_187 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__59edbf5edc = _Cell(value_187, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__59edbf5edc)
        value_188 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__36816b8e8e = _Cell(value_188, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__36816b8e8e)
        value_189 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__6358854ebb = _Cell(value_189, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__6358854ebb)
        value_190 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__d4c30f6274 = _Cell(value_190, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__d4c30f6274)
        value_191 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__189995f2b0 = _Cell(value_191, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__189995f2b0)
        value_192 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__88752017fd = _Cell(value_192, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__88752017fd)
        value_193 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__762d7a0a95 = _Cell(value_193, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__762d7a0a95)
        value_194 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__a6bfe9074b = _Cell(value_194, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__a6bfe9074b)
        value_195 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__bb38bcb593 = _Cell(value_195, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__bb38bcb593)
        value_196 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__f4e9b2be9f = _Cell(value_196, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__f4e9b2be9f)
        value_197 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__27fe99ff13 = _Cell(value_197, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__27fe99ff13)
        value_198 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__41ed3c051f = _Cell(value_198, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__41ed3c051f)
        value_199 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__40eb001825 = _Cell(value_199, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__40eb001825)
        value_200 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__f489be4e6e = _Cell(value_200, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__f489be4e6e)
        value_201 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__61959cd608 = _Cell(value_201, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__61959cd608)
        value_202 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__1c47f9c7ac = _Cell(value_202, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__1c47f9c7ac)
        value_203 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__ee64768df8 = _Cell(value_203, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__ee64768df8)
        value_204 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__855dcbb2d9 = _Cell(value_204, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__855dcbb2d9)
        value_205 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__b5cdb0a660 = _Cell(value_205, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__b5cdb0a660)
        value_206 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__90aa073cfe = _Cell(value_206, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__90aa073cfe)
        value_207 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__88fbf3299d = _Cell(value_207, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__88fbf3299d)
        value_208 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_icons__e9adce7a19 = _Cell(value_208, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_icons__e9adce7a19)
        value_209 = _roots.keep(None)
        state.global_t2p_css_85ec399e35a48b203ed52830bac94b48_594bca7ae7 = _Cell(value_209, True)
        state._global_roots.append(state.global_t2p_css_85ec399e35a48b203ed52830bac94b48_594bca7ae7)
        value_210 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_Toast__4989748c6f = _Cell(value_210, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_Toast__4989748c6f)
        value_211 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_Toast__048a428dc4 = _Cell(value_211, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_Toast__048a428dc4)
        value_212 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_Toast__d0f1e8d6d3 = _Cell(value_212, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_Toast__d0f1e8d6d3)
        value_213 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_Toast__0763135dba = _Cell(value_213, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_Toast__0763135dba)
        value_214 = _roots.keep(None)
        state.global_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_a2e3b184fa = _Cell(value_214, True)
        state._global_roots.append(state.global_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_a2e3b184fa)
        value_215 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_StateD_b625ae4bf2 = _Cell(value_215, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_StateD_b625ae4bf2)
        value_216 = _roots.keep(None)
        state.global_packages_client_ui_primitives_src_StateD_56569e130d = _Cell(value_216, True)
        state._global_roots.append(state.global_packages_client_ui_primitives_src_StateD_56569e130d)
        value_217 = _roots.keep(None)
        state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6 = _Cell(value_217, True)
        state._global_roots.append(state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6)
        value_218 = _roots.keep(None)
        state.global_apps_desktop_src_client_WelcomePage_tsx__908e355e52 = _Cell(value_218, True)
        state._global_roots.append(state.global_apps_desktop_src_client_WelcomePage_tsx__908e355e52)
        value_219 = _roots.keep(None)
        state.global_apps_desktop_src_client_welcome_tsx_cont_39e0daefd9 = _Cell(value_219, True)
        state._global_roots.append(state.global_apps_desktop_src_client_welcome_tsx_cont_39e0daefd9)
        value_220 = _roots.keep(None)
        state.global_apps_desktop_src_client_welcome_tsx_root_9722dd7344 = _Cell(value_220, True)
        state._global_roots.append(state.global_apps_desktop_src_client_welcome_tsx_root_9722dd7344)
        value_221 = _roots.keep(None)
        state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194 = _Cell(value_221, True)
        state._global_roots.append(state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194)
        value_222 = _roots.keep(None)
        state.global_apps_desktop_src_client_welcome_tsx__ini_8ba20cb2ec = _Cell(value_222, True)
        state._global_roots.append(state.global_apps_desktop_src_client_welcome_tsx__ini_8ba20cb2ec)
        value_223 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_locale_ts_e_18d42dd9f8 = _Cell(value_223, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_locale_ts_e_18d42dd9f8)
        value_224 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_locale_ts_z_6ff034134c = _Cell(value_224, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_locale_ts_z_6ff034134c)
        value_225 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_locale_ts_j_9f6558e084 = _Cell(value_225, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_locale_ts_j_9f6558e084)
        value_226 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_locale_ts_e_0b78f03add = _Cell(value_226, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_locale_ts_e_0b78f03add)
        value_227 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_locale_ts_f_4a8660b071 = _Cell(value_227, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_locale_ts_f_4a8660b071)
        value_228 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_locale_ts_d_3f0f512bd0 = _Cell(value_228, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_locale_ts_d_3f0f512bd0)
        value_229 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_locale_ts_r_00ba23ae85 = _Cell(value_229, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_locale_ts_r_00ba23ae85)
        value_230 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_locale_ts_p_4ab781e201 = _Cell(value_230, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_locale_ts_p_4ab781e201)
        value_231 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_locale_ts_d_a80d3ac120 = _Cell(value_231, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_locale_ts_d_a80d3ac120)
        value_232 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_locale_ts_t_35955e93d9 = _Cell(value_232, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_locale_ts_t_35955e93d9)
        value_233 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_locale_ts___3e6d2d4fc6 = _Cell(value_233, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_locale_ts___3e6d2d4fc6)
        value_234 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_welcome_api_bff1097578 = _Cell(value_234, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_welcome_api_bff1097578)
        value_235 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1 = _Cell(value_235, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1)
        value_236 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_welcome_api_d70b8dc4d4 = _Cell(value_236, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_welcome_api_d70b8dc4d4)
        value_237 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_preload_wel_94c10ba9ca = _Cell(value_237, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_preload_wel_94c10ba9ca)
        value_238 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_preload_wel_f55d2be1b7 = _Cell(value_238, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_preload_wel_f55d2be1b7)
        value_239 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_preload_wel_2ca8d52a60 = _Cell(value_239, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_preload_wel_2ca8d52a60)
        value_240 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_preload_wel_147f495f03 = _Cell(value_240, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_preload_wel_147f495f03)
        value_241 = _roots.keep(None)
        state.global_t2p_preload_apps_desktop_src_preload_wel_78f303907e = _Cell(value_241, True)
        state._global_roots.append(state.global_t2p_preload_apps_desktop_src_preload_wel_78f303907e)
        value_242 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_welcome_api_ts_4c5c250e34 = _Cell(value_242, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_welcome_api_ts_4c5c250e34)
        value_243 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80 = _Cell(value_243, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80)
        value_244 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_welcome_api_ts_2228d5b871 = _Cell(value_244, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_welcome_api_ts_2228d5b871)
        value_245 = _roots.keep(None)
        state.global_welcome_main_operations_pendingWelcomeNo_1452421593 = _Cell(value_245, True)
        state._global_roots.append(state.global_welcome_main_operations_pendingWelcomeNo_1452421593)
        value_246 = _roots.keep(None)
        state.global_welcome_main_operations_analyticsEnabled_5c37c2e555 = _Cell(value_246, True)
        state._global_roots.append(state.global_welcome_main_operations_analyticsEnabled_5c37c2e555)
        value_247 = _roots.keep(None)
        state.global_welcome_main_operations_welcomeBackend_2_b02b9ec457 = _Cell(value_247, True)
        state._global_roots.append(state.global_welcome_main_operations_welcomeBackend_2_b02b9ec457)
        value_248 = _roots.keep(None)
        state.global_welcome_main_operations_track_23400____0daa460925 = _Cell(value_248, True)
        state._global_roots.append(state.global_welcome_main_operations_track_23400____0daa460925)
        value_249 = _roots.keep(None)
        state.global_welcome_main_operations__initialization__add01c323c = _Cell(value_249, True)
        state._global_roots.append(state.global_welcome_main_operations__initialization__add01c323c)
        value_250 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_welcome_window_9b4b2dcc0b = _Cell(value_250, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_welcome_window_9b4b2dcc0b)
        value_251 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc = _Cell(value_251, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc)
        value_252 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_welcome_window_2ceb80a771 = _Cell(value_252, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_welcome_window_2ceb80a771)
        value_253 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_locale_ts_en_9_a73e686022 = _Cell(value_253, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_locale_ts_en_9_a73e686022)
        value_254 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_locale_ts_zh_1_0b93fc4b14 = _Cell(value_254, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_locale_ts_zh_1_0b93fc4b14)
        value_255 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_locale_ts_ja_2_c877c68bee = _Cell(value_255, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_locale_ts_ja_2_c877c68bee)
        value_256 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_locale_ts_es_3_ad3408a4da = _Cell(value_256, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_locale_ts_es_3_ad3408a4da)
        value_257 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_locale_ts_fr_5_3641ca66e8 = _Cell(value_257, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_locale_ts_fr_5_3641ca66e8)
        value_258 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_locale_ts_de_6_22a0a4f373 = _Cell(value_258, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_locale_ts_de_6_22a0a4f373)
        value_259 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_locale_ts_ru_8_9b5db94c3b = _Cell(value_259, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_locale_ts_ru_8_9b5db94c3b)
        value_260 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_locale_ts_pt_1_f094e8b5bb = _Cell(value_260, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_locale_ts_pt_1_f094e8b5bb)
        value_261 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_locale_ts_dict_ecf0b3aaa1 = _Cell(value_261, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_locale_ts_dict_ecf0b3aaa1)
        value_262 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_locale_ts_t2p__0cb662b282 = _Cell(value_262, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_locale_ts_t2p__0cb662b282)
        value_263 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_locale_ts__ini_12b3bb049e = _Cell(value_263, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_locale_ts__ini_12b3bb049e)
        value_264 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0 = _Cell(value_264, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0)
        value_265 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_startup_error__44133aa1d2 = _Cell(value_265, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_startup_error__44133aa1d2)
        value_266 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_fatal_recovery_acb98c098a = _Cell(value_266, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_fatal_recovery_acb98c098a)
        value_267 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_fatal_recovery_a4e45db605 = _Cell(value_267, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_fatal_recovery_a4e45db605)
        value_268 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_fatal_recovery_42351bd881 = _Cell(value_268, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_fatal_recovery_42351bd881)
        value_269 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_fatal_recovery_12fe1926ed = _Cell(value_269, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_fatal_recovery_12fe1926ed)
        value_270 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_fatal_recovery_8328e50288 = _Cell(value_270, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_fatal_recovery_8328e50288)
        value_271 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_fatal_recovery_53b0ed3ec1 = _Cell(value_271, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_fatal_recovery_53b0ed3ec1)
        value_272 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_microphone_per_16bb323728 = _Cell(value_272, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_microphone_per_16bb323728)
        value_273 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_microphone_per_fe3a1b7a55 = _Cell(value_273, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_microphone_per_fe3a1b7a55)
        value_274 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_update_error_t_e18f0cbcda = _Cell(value_274, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_update_error_t_e18f0cbcda)
        value_275 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a = _Cell(value_275, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a)
        value_276 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_update_error_t_f4c842a1d0 = _Cell(value_276, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_update_error_t_f4c842a1d0)
        value_277 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_update_window__9f6dfc94fa = _Cell(value_277, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_update_window__9f6dfc94fa)
        value_278 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_update_window__c19ed29ecc = _Cell(value_278, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_update_window__c19ed29ecc)
        value_279 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_update_window__eec207f3df = _Cell(value_279, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_update_window__eec207f3df)
        value_280 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_web_document_t_b6286ececb = _Cell(value_280, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_web_document_t_b6286ececb)
        value_281 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_web_document_t_88947fd7c7 = _Cell(value_281, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_web_document_t_88947fd7c7)
        value_282 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_web_document_t_3e057410ec = _Cell(value_282, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_web_document_t_3e057410ec)
        value_283 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_web_document_t_6200ffe844 = _Cell(value_283, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_web_document_t_6200ffe844)
        value_284 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_web_document_t_0120dac804 = _Cell(value_284, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_web_document_t_0120dac804)
        value_285 = _roots.keep(None)
        state.global_t2p_main_apps_desktop_src_web_document_t_451ba8f806 = _Cell(value_285, True)
        state._global_roots.append(state.global_t2p_main_apps_desktop_src_web_document_t_451ba8f806)
        value_286 = _roots.keep(None)
        state.global_t2p_main_packages_typert_protocol_src_js_c3dfe6dc18 = _Cell(value_286, True)
        state._global_roots.append(state.global_t2p_main_packages_typert_protocol_src_js_c3dfe6dc18)
        value_287 = _roots.keep(None)
        state.global_t2p_main_packages_typert_protocol_src_js_cbb09dab32 = _Cell(value_287, True)
        state._global_roots.append(state.global_t2p_main_packages_typert_protocol_src_js_cbb09dab32)
        value_288 = _roots.keep(None)
        state.global_browser_replay_driver__startup__initiali_d7bb474231 = _Cell(value_288, True)
        state._global_roots.append(state.global_browser_replay_driver__startup__initiali_d7bb474231)
        value_289 = unit_d4e95d6e4c29.fn_t2p_css_6e1c27d49ddac429509474c92f69398c_0eb6119ebc(state)
        _roots.operands[-1].append(value_289)
        state.global_t2p_css_6e1c27d49ddac429509474c92f69398c_5fd9a1f690.value = value_289
        value_290 = unit_829bb147c568.fn_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_10ad15478a(state)
        _roots.operands[-1].append(value_290)
        state.global_t2p_css_be5f13d9f58c0978a7e114b3e4c60066_304a69081e.value = value_290
        value_291 = unit_5d028e903010.fn_packages_client_ui_primitives_src_icons__8239f63589(state)
        _roots.operands[-1].append(value_291)
        state.global_packages_client_ui_primitives_src_icons__8d5e032e66.value = value_291
        value_292 = unit_76bf5468b647.fn_packages_client_ui_primitives_src_icons__0b005fb79e(state)
        _roots.operands[-1].append(value_292)
        state.global_packages_client_ui_primitives_src_icons__751f6d79fe.value = value_292
        value_293 = unit_11a630c1f811.fn_packages_client_ui_primitives_src_icons__f8e113c673(state)
        _roots.operands[-1].append(value_293)
        state.global_packages_client_ui_primitives_src_icons__694600f072.value = value_293
        value_294 = unit_76bf5468b647.fn_packages_client_ui_primitives_src_icons__fb36ba237f(state)
        _roots.operands[-1].append(value_294)
        state.global_packages_client_ui_primitives_src_icons__44ade8c41d.value = value_294
        value_295 = unit_bbc2722293c7.fn_packages_client_ui_primitives_src_icons__e038baeb72(state)
        _roots.operands[-1].append(value_295)
        state.global_packages_client_ui_primitives_src_icons__dc3faaf52c.value = value_295
        value_296 = unit_4b920c75d4e8.fn_packages_client_ui_primitives_src_icons__6e6b2ae8d8(state)
        _roots.operands[-1].append(value_296)
        state.global_packages_client_ui_primitives_src_icons__7aa78f62d5.value = value_296
        value_297 = unit_bbc2722293c7.fn_packages_client_ui_primitives_src_icons__471cbd340b(state)
        state.global_packages_client_ui_primitives_src_icons__76e4a7f99a.value = value_297
        value_298 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__b8efb79eef(state)
        _roots.operands[-1].append(value_298)
        state.global_packages_client_ui_primitives_src_icons__e292df6d99.value = value_298
        value_299 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__90121bd5b7(state)
        _roots.operands[-1].append(value_299)
        state.global_packages_client_ui_primitives_src_icons__4a55134aab.value = value_299
        value_300 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__129a9a52e7(state)
        _roots.operands[-1].append(value_300)
        state.global_packages_client_ui_primitives_src_icons__c34acc7fd9.value = value_300
        value_301 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__143a341e15(state)
        _roots.operands[-1].append(value_301)
        state.global_packages_client_ui_primitives_src_icons__553e20d90c.value = value_301
        value_302 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__e94b4e0299(state)
        _roots.operands[-1].append(value_302)
        state.global_packages_client_ui_primitives_src_icons__2da0299459.value = value_302
        value_303 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__57c781f599(state)
        _roots.operands[-1].append(value_303)
        state.global_packages_client_ui_primitives_src_icons__20d351d994.value = value_303
        value_304 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__9fe30d11e8(state)
        _roots.operands[-1].append(value_304)
        state.global_packages_client_ui_primitives_src_icons__d8e60ffc60.value = value_304
        value_305 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__3d44aae6f5(state)
        _roots.operands[-1].append(value_305)
        state.global_packages_client_ui_primitives_src_icons__5fb8c4aa1e.value = value_305
        value_306 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__938994150c(state)
        _roots.operands[-1].append(value_306)
        state.global_packages_client_ui_primitives_src_icons__af1ddb3dc8.value = value_306
        value_307 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__9646b2daf4(state)
        _roots.operands[-1].append(value_307)
        state.global_packages_client_ui_primitives_src_icons__16eb787991.value = value_307
        value_308 = unit_33c21925dadd.fn_packages_client_ui_primitives_src_icons__5df0c61676(state)
        _roots.operands[-1].append(value_308)
        state.global_packages_client_ui_primitives_src_icons__6492f60211.value = value_308
        value_309 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__0a0ef27235(state)
        _roots.operands[-1].append(value_309)
        state.global_packages_client_ui_primitives_src_icons__f2a5891add.value = value_309
        value_310 = unit_4b2ea7e94c91.fn_packages_client_ui_primitives_src_icons__b6f366262c(state)
        _roots.operands[-1].append(value_310)
        state.global_packages_client_ui_primitives_src_icons__bc974b611d.value = value_310
        value_311 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__8af45ea4b6(state)
        _roots.operands[-1].append(value_311)
        state.global_packages_client_ui_primitives_src_icons__bfea6ede03.value = value_311
        value_312 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__d5084eebf6(state)
        _roots.operands[-1].append(value_312)
        state.global_packages_client_ui_primitives_src_icons__167c9d010f.value = value_312
        value_313 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__2b2033b27e(state)
        _roots.operands[-1].append(value_313)
        state.global_packages_client_ui_primitives_src_icons__2442618146.value = value_313
        value_314 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__97a9c2d555(state)
        _roots.operands[-1].append(value_314)
        state.global_packages_client_ui_primitives_src_icons__863d40e7a5.value = value_314
        value_315 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__84b056f131(state)
        _roots.operands[-1].append(value_315)
        state.global_packages_client_ui_primitives_src_icons__304018d3d9.value = value_315
        value_316 = unit_51fbe2345311.fn_packages_client_ui_primitives_src_icons__653707a3a6(state)
        _roots.operands[-1].append(value_316)
        state.global_packages_client_ui_primitives_src_icons__6e865cd3c9.value = value_316
        value_317 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__fb0404eace(state)
        _roots.operands[-1].append(value_317)
        state.global_packages_client_ui_primitives_src_icons__b16f9f619a.value = value_317
        value_318 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__5ddab6360b(state)
        _roots.operands[-1].append(value_318)
        state.global_packages_client_ui_primitives_src_icons__f4d8e29448.value = value_318
        value_319 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__9bef959430(state)
        _roots.operands[-1].append(value_319)
        state.global_packages_client_ui_primitives_src_icons__0a246ee558.value = value_319
        value_320 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__10f094dae0(state)
        _roots.operands[-1].append(value_320)
        state.global_packages_client_ui_primitives_src_icons__2b5b5ac72b.value = value_320
        value_321 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__3b9fa65e4e(state)
        _roots.operands[-1].append(value_321)
        state.global_packages_client_ui_primitives_src_icons__ec27ab04b1.value = value_321
        value_322 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__760d7f4f99(state)
        _roots.operands[-1].append(value_322)
        state.global_packages_client_ui_primitives_src_icons__b1bfb246ea.value = value_322
        value_323 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__620f4abf35(state)
        _roots.operands[-1].append(value_323)
        state.global_packages_client_ui_primitives_src_icons__fc25422f93.value = value_323
        value_324 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__b690ee014d(state)
        _roots.operands[-1].append(value_324)
        state.global_packages_client_ui_primitives_src_icons__d4db703109.value = value_324
        value_325 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__5438e682c9(state)
        _roots.operands[-1].append(value_325)
        state.global_packages_client_ui_primitives_src_icons__ebf0916070.value = value_325
        value_326 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__3ba0ae5fff(state)
        _roots.operands[-1].append(value_326)
        state.global_packages_client_ui_primitives_src_icons__1a7dcbb2bd.value = value_326
        value_327 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__f4947e52ba(state)
        _roots.operands[-1].append(value_327)
        state.global_packages_client_ui_primitives_src_icons__fad99557ba.value = value_327
        value_328 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__dfe9360072(state)
        _roots.operands[-1].append(value_328)
        state.global_packages_client_ui_primitives_src_icons__ec42a7e31a.value = value_328
        value_329 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__d73a95d63b(state)
        _roots.operands[-1].append(value_329)
        state.global_packages_client_ui_primitives_src_icons__4531c3e7ab.value = value_329
        value_330 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__6b8ece7cc5(state)
        _roots.operands[-1].append(value_330)
        state.global_packages_client_ui_primitives_src_icons__7a5effd066.value = value_330
        value_331 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__8715101e6a(state)
        _roots.operands[-1].append(value_331)
        state.global_packages_client_ui_primitives_src_icons__cc37cc76c3.value = value_331
        value_332 = unit_51fbe2345311.fn_packages_client_ui_primitives_src_icons__600b91a565(state)
        _roots.operands[-1].append(value_332)
        state.global_packages_client_ui_primitives_src_icons__a51639dc22.value = value_332
        value_333 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__083447201c(state)
        _roots.operands[-1].append(value_333)
        state.global_packages_client_ui_primitives_src_icons__139dc34ba7.value = value_333
        value_334 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__29b76f584a(state)
        _roots.operands[-1].append(value_334)
        state.global_packages_client_ui_primitives_src_icons__63476bbf64.value = value_334
        value_335 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__7a940cd06b(state)
        _roots.operands[-1].append(value_335)
        state.global_packages_client_ui_primitives_src_icons__4d8ab6feb6.value = value_335
        value_336 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__b7c789502f(state)
        _roots.operands[-1].append(value_336)
        state.global_packages_client_ui_primitives_src_icons__3f15ebe9ed.value = value_336
        value_337 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__6150555be9(state)
        _roots.operands[-1].append(value_337)
        state.global_packages_client_ui_primitives_src_icons__f5806dfdbc.value = value_337
        value_338 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__4a9911c88f(state)
        _roots.operands[-1].append(value_338)
        state.global_packages_client_ui_primitives_src_icons__ad4bf54d6a.value = value_338
        value_339 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__2f64d91f50(state)
        _roots.operands[-1].append(value_339)
        state.global_packages_client_ui_primitives_src_icons__e1a2c2b850.value = value_339
        value_340 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__0bdc9ea851(state)
        _roots.operands[-1].append(value_340)
        state.global_packages_client_ui_primitives_src_icons__8436eb402d.value = value_340
        value_341 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__0ba0d50c5c(state)
        _roots.operands[-1].append(value_341)
        state.global_packages_client_ui_primitives_src_icons__28263bc4af.value = value_341
        value_342 = unit_e40dee95250b.fn_packages_client_ui_primitives_src_icons__229673acf9(state)
        _roots.operands[-1].append(value_342)
        state.global_packages_client_ui_primitives_src_icons__0e2134373c.value = value_342
        value_343 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__d635db9bb3(state)
        _roots.operands[-1].append(value_343)
        state.global_packages_client_ui_primitives_src_icons__e426c613fc.value = value_343
        value_344 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__f9c0c1c844(state)
        _roots.operands[-1].append(value_344)
        state.global_packages_client_ui_primitives_src_icons__1b97f350f4.value = value_344
        value_345 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__dc46eecd94(state)
        _roots.operands[-1].append(value_345)
        state.global_packages_client_ui_primitives_src_icons__cb6378fdef.value = value_345
        value_346 = unit_33c21925dadd.fn_packages_client_ui_primitives_src_icons__3e80026c52(state)
        _roots.operands[-1].append(value_346)
        state.global_packages_client_ui_primitives_src_icons__f372074b23.value = value_346
        value_347 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__7dab06588f(state)
        _roots.operands[-1].append(value_347)
        state.global_packages_client_ui_primitives_src_icons__a372ea4c4b.value = value_347
        value_348 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__438d0888aa(state)
        _roots.operands[-1].append(value_348)
        state.global_packages_client_ui_primitives_src_icons__eb73171b23.value = value_348
        value_349 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__f0b6b66a89(state)
        _roots.operands[-1].append(value_349)
        state.global_packages_client_ui_primitives_src_icons__4ae5917515.value = value_349
        value_350 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__73047999a1(state)
        _roots.operands[-1].append(value_350)
        state.global_packages_client_ui_primitives_src_icons__8ea2b1e837.value = value_350
        value_351 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__24dfcb5534(state)
        _roots.operands[-1].append(value_351)
        state.global_packages_client_ui_primitives_src_icons__926ab66a35.value = value_351
        value_352 = unit_33c21925dadd.fn_packages_client_ui_primitives_src_icons__96508a76ac(state)
        _roots.operands[-1].append(value_352)
        state.global_packages_client_ui_primitives_src_icons__e79422bd82.value = value_352
        value_353 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__5d1b85fc17(state)
        _roots.operands[-1].append(value_353)
        state.global_packages_client_ui_primitives_src_icons__4835a3cdd0.value = value_353
        value_354 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__d97e169595(state)
        _roots.operands[-1].append(value_354)
        state.global_packages_client_ui_primitives_src_icons__8d50828ca4.value = value_354
        value_355 = unit_e40dee95250b.fn_packages_client_ui_primitives_src_icons__c9dd6256aa(state)
        _roots.operands[-1].append(value_355)
        state.global_packages_client_ui_primitives_src_icons__2bb94e7889.value = value_355
        value_356 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__e29ce39fd7(state)
        _roots.operands[-1].append(value_356)
        state.global_packages_client_ui_primitives_src_icons__2631e16973.value = value_356
        value_357 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__16861db866(state)
        _roots.operands[-1].append(value_357)
        state.global_packages_client_ui_primitives_src_icons__f8e044c48b.value = value_357
        value_358 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__4ea0e6fcb4(state)
        _roots.operands[-1].append(value_358)
        state.global_packages_client_ui_primitives_src_icons__9d395b9714.value = value_358
        value_359 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__ce4e1b36b6(state)
        _roots.operands[-1].append(value_359)
        state.global_packages_client_ui_primitives_src_icons__deae8b9c9f.value = value_359
        value_360 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__8cfab659d0(state)
        _roots.operands[-1].append(value_360)
        state.global_packages_client_ui_primitives_src_icons__efd586454b.value = value_360
        value_361 = unit_4b2ea7e94c91.fn_packages_client_ui_primitives_src_icons__993265ceb1(state)
        _roots.operands[-1].append(value_361)
        state.global_packages_client_ui_primitives_src_icons__95a895f0f3.value = value_361
        value_362 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__b55dfc2c82(state)
        _roots.operands[-1].append(value_362)
        state.global_packages_client_ui_primitives_src_icons__1638491f0d.value = value_362
        value_363 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__48970185c9(state)
        _roots.operands[-1].append(value_363)
        state.global_packages_client_ui_primitives_src_icons__cfe3273c79.value = value_363
        value_364 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__3a6d6709ed(state)
        _roots.operands[-1].append(value_364)
        state.global_packages_client_ui_primitives_src_icons__b14d6e91c4.value = value_364
        value_365 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__aaebea9aa8(state)
        _roots.operands[-1].append(value_365)
        state.global_packages_client_ui_primitives_src_icons__0e9e1e96b0.value = value_365
        value_366 = unit_e40dee95250b.fn_packages_client_ui_primitives_src_icons__3bab0aeb84(state)
        _roots.operands[-1].append(value_366)
        state.global_packages_client_ui_primitives_src_icons__cf1d547112.value = value_366
        value_367 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__e275865e6c(state)
        _roots.operands[-1].append(value_367)
        state.global_packages_client_ui_primitives_src_icons__4026dc45eb.value = value_367
        value_368 = unit_e40dee95250b.fn_packages_client_ui_primitives_src_icons__dc7b93d99b(state)
        _roots.operands[-1].append(value_368)
        state.global_packages_client_ui_primitives_src_icons__a2d10e20f4.value = value_368
        value_369 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__6e53346ae3(state)
        _roots.operands[-1].append(value_369)
        state.global_packages_client_ui_primitives_src_icons__e30e75eb77.value = value_369
        value_370 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__3b740f11eb(state)
        _roots.operands[-1].append(value_370)
        state.global_packages_client_ui_primitives_src_icons__c6bbc5ff80.value = value_370
        value_371 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__e8554f2a2d(state)
        _roots.operands[-1].append(value_371)
        state.global_packages_client_ui_primitives_src_icons__4c3e66582e.value = value_371
        value_372 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__b3fd2b2774(state)
        _roots.operands[-1].append(value_372)
        state.global_packages_client_ui_primitives_src_icons__38d27e92f7.value = value_372
        value_373 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__9cb9bdcf11(state)
        _roots.operands[-1].append(value_373)
        state.global_packages_client_ui_primitives_src_icons__1945759d7a.value = value_373
        value_374 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__a91ffca476(state)
        _roots.operands[-1].append(value_374)
        state.global_packages_client_ui_primitives_src_icons__12e58151e6.value = value_374
        value_375 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__6e3f128dc8(state)
        _roots.operands[-1].append(value_375)
        state.global_packages_client_ui_primitives_src_icons__bd51bbdb05.value = value_375
        value_376 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__a90abb4a69(state)
        _roots.operands[-1].append(value_376)
        state.global_packages_client_ui_primitives_src_icons__8e03c8c77d.value = value_376
        value_377 = unit_4b2ea7e94c91.fn_packages_client_ui_primitives_src_icons__3bc4e41aa4(state)
        _roots.operands[-1].append(value_377)
        state.global_packages_client_ui_primitives_src_icons__185fb77996.value = value_377
        value_378 = unit_4b2ea7e94c91.fn_packages_client_ui_primitives_src_icons__ce352dda3a(state)
        _roots.operands[-1].append(value_378)
        state.global_packages_client_ui_primitives_src_icons__8fcc292f66.value = value_378
        value_379 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__d35b0ab606(state)
        _roots.operands[-1].append(value_379)
        state.global_packages_client_ui_primitives_src_icons__172837f714.value = value_379
        value_380 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__45647c4614(state)
        _roots.operands[-1].append(value_380)
        state.global_packages_client_ui_primitives_src_icons__ea9faeaa55.value = value_380
        value_381 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__df2e8983d5(state)
        _roots.operands[-1].append(value_381)
        state.global_packages_client_ui_primitives_src_icons__377fc6d84f.value = value_381
        value_382 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__5a8e59ab68(state)
        _roots.operands[-1].append(value_382)
        state.global_packages_client_ui_primitives_src_icons__a2860d4513.value = value_382
        value_383 = unit_33c21925dadd.fn_packages_client_ui_primitives_src_icons__91341ed758(state)
        _roots.operands[-1].append(value_383)
        state.global_packages_client_ui_primitives_src_icons__69b1c580b2.value = value_383
        value_384 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__135466e309(state)
        _roots.operands[-1].append(value_384)
        state.global_packages_client_ui_primitives_src_icons__e14d9b2481.value = value_384
        value_385 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__15ae6461c7(state)
        _roots.operands[-1].append(value_385)
        state.global_packages_client_ui_primitives_src_icons__531aca1d38.value = value_385
        value_386 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__fee55d508a(state)
        _roots.operands[-1].append(value_386)
        state.global_packages_client_ui_primitives_src_icons__b584de9c18.value = value_386
        value_387 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__998896b5d9(state)
        _roots.operands[-1].append(value_387)
        state.global_packages_client_ui_primitives_src_icons__44326a9155.value = value_387
        value_388 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__1b5d709c56(state)
        _roots.operands[-1].append(value_388)
        state.global_packages_client_ui_primitives_src_icons__07f9def897.value = value_388
        value_389 = unit_e40dee95250b.fn_packages_client_ui_primitives_src_icons__ee9efa7b45(state)
        _roots.operands[-1].append(value_389)
        state.global_packages_client_ui_primitives_src_icons__b963d51e53.value = value_389
        value_390 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__e473a6d8a8(state)
        _roots.operands[-1].append(value_390)
        state.global_packages_client_ui_primitives_src_icons__1e9d5c7708.value = value_390
        value_391 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__917d76cbb1(state)
        _roots.operands[-1].append(value_391)
        state.global_packages_client_ui_primitives_src_icons__058e744feb.value = value_391
        value_392 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__2aa0d5ed1b(state)
        _roots.operands[-1].append(value_392)
        state.global_packages_client_ui_primitives_src_icons__daa54bd8f5.value = value_392
        value_393 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__bab5b88c07(state)
        _roots.operands[-1].append(value_393)
        state.global_packages_client_ui_primitives_src_icons__4d7e6eeb19.value = value_393
        value_394 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__d6fb107a6e(state)
        _roots.operands[-1].append(value_394)
        state.global_packages_client_ui_primitives_src_icons__9b8e15f6da.value = value_394
        value_395 = unit_d720db95867d.fn_packages_client_ui_primitives_src_icons__f5b9ce9b86(state)
        _roots.operands[-1].append(value_395)
        state.global_packages_client_ui_primitives_src_icons__d6ad1c836a.value = value_395
        value_396 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__db96fbbd6c(state)
        _roots.operands[-1].append(value_396)
        state.global_packages_client_ui_primitives_src_icons__d1137305f0.value = value_396
        value_397 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__35b59c9477(state)
        _roots.operands[-1].append(value_397)
        state.global_packages_client_ui_primitives_src_icons__1d838e0a9d.value = value_397
        value_398 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__232d909280(state)
        _roots.operands[-1].append(value_398)
        state.global_packages_client_ui_primitives_src_icons__4684123a5e.value = value_398
        value_399 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__730cc738b5(state)
        _roots.operands[-1].append(value_399)
        state.global_packages_client_ui_primitives_src_icons__169312e7ba.value = value_399
        value_400 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__fc7d19a636(state)
        _roots.operands[-1].append(value_400)
        state.global_packages_client_ui_primitives_src_icons__6dbac9b36d.value = value_400
        value_401 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__964b3eaf0a(state)
        _roots.operands[-1].append(value_401)
        state.global_packages_client_ui_primitives_src_icons__8ecb89d60d.value = value_401
        value_402 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__ceb944834a(state)
        _roots.operands[-1].append(value_402)
        state.global_packages_client_ui_primitives_src_icons__a1672a8567.value = value_402
        value_403 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__8eca471949(state)
        _roots.operands[-1].append(value_403)
        state.global_packages_client_ui_primitives_src_icons__789b51b98b.value = value_403
        value_404 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__bea2571f03(state)
        _roots.operands[-1].append(value_404)
        state.global_packages_client_ui_primitives_src_icons__e969d49082.value = value_404
        value_405 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__33b886ac76(state)
        _roots.operands[-1].append(value_405)
        state.global_packages_client_ui_primitives_src_icons__1a95cd89c5.value = value_405
        value_406 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__c71c73cc5b(state)
        _roots.operands[-1].append(value_406)
        state.global_packages_client_ui_primitives_src_icons__e1b1892d5a.value = value_406
        value_407 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__023f9de013(state)
        _roots.operands[-1].append(value_407)
        state.global_packages_client_ui_primitives_src_icons__c889fb8bf5.value = value_407
        value_408 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__a3a8b9a6be(state)
        _roots.operands[-1].append(value_408)
        state.global_packages_client_ui_primitives_src_icons__a137ce4188.value = value_408
        value_409 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__979cde5cc7(state)
        _roots.operands[-1].append(value_409)
        state.global_packages_client_ui_primitives_src_icons__961c48cf21.value = value_409
        value_410 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__22b0fb4101(state)
        _roots.operands[-1].append(value_410)
        state.global_packages_client_ui_primitives_src_icons__f69a49e1ec.value = value_410
        value_411 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__a8673adc8c(state)
        _roots.operands[-1].append(value_411)
        state.global_packages_client_ui_primitives_src_icons__398b7db74c.value = value_411
        value_412 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__de000a289c(state)
        _roots.operands[-1].append(value_412)
        state.global_packages_client_ui_primitives_src_icons__4dc7242755.value = value_412
        value_413 = unit_51fbe2345311.fn_packages_client_ui_primitives_src_icons__5c52debd51(state)
        _roots.operands[-1].append(value_413)
        state.global_packages_client_ui_primitives_src_icons__c470b2063b.value = value_413
        value_414 = unit_d720db95867d.fn_packages_client_ui_primitives_src_icons__f7ba0293e6(state)
        _roots.operands[-1].append(value_414)
        state.global_packages_client_ui_primitives_src_icons__0aac409748.value = value_414
        value_415 = unit_e40dee95250b.fn_packages_client_ui_primitives_src_icons__85de86f2a5(state)
        _roots.operands[-1].append(value_415)
        state.global_packages_client_ui_primitives_src_icons__b17f0dc586.value = value_415
        value_416 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__376625a84c(state)
        _roots.operands[-1].append(value_416)
        state.global_packages_client_ui_primitives_src_icons__cfa15e0b3a.value = value_416
        value_417 = unit_33c21925dadd.fn_packages_client_ui_primitives_src_icons__5bd491468e(state)
        _roots.operands[-1].append(value_417)
        state.global_packages_client_ui_primitives_src_icons__a6e35b2542.value = value_417
        value_418 = unit_33c21925dadd.fn_packages_client_ui_primitives_src_icons__12b0a3f5f2(state)
        _roots.operands[-1].append(value_418)
        state.global_packages_client_ui_primitives_src_icons__4c7bf99162.value = value_418
        value_419 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__1a38b82c1c(state)
        _roots.operands[-1].append(value_419)
        state.global_packages_client_ui_primitives_src_icons__c1c7a7e72c.value = value_419
        value_420 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__28658b13f5(state)
        _roots.operands[-1].append(value_420)
        state.global_packages_client_ui_primitives_src_icons__80731718fe.value = value_420
        value_421 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__44f43707db(state)
        _roots.operands[-1].append(value_421)
        state.global_packages_client_ui_primitives_src_icons__76de92ffa5.value = value_421
        value_422 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__3eb61066f4(state)
        _roots.operands[-1].append(value_422)
        state.global_packages_client_ui_primitives_src_icons__f8ef4021af.value = value_422
        value_423 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__5484cfc09e(state)
        _roots.operands[-1].append(value_423)
        state.global_packages_client_ui_primitives_src_icons__079d646ac8.value = value_423
        value_424 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__c226c49123(state)
        _roots.operands[-1].append(value_424)
        state.global_packages_client_ui_primitives_src_icons__0c0423e745.value = value_424
        value_425 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__c408647008(state)
        _roots.operands[-1].append(value_425)
        state.global_packages_client_ui_primitives_src_icons__ec76d2a5d6.value = value_425
        value_426 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__4d1c0392fb(state)
        _roots.operands[-1].append(value_426)
        state.global_packages_client_ui_primitives_src_icons__a85d54bb6f.value = value_426
        value_427 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__4ccc18d95d(state)
        _roots.operands[-1].append(value_427)
        state.global_packages_client_ui_primitives_src_icons__1dda8dcd31.value = value_427
        value_428 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__ac6b9ba28d(state)
        _roots.operands[-1].append(value_428)
        state.global_packages_client_ui_primitives_src_icons__626a095b87.value = value_428
        value_429 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__2a39e5f7ef(state)
        _roots.operands[-1].append(value_429)
        state.global_packages_client_ui_primitives_src_icons__cd7b1a129b.value = value_429
        value_430 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__cd3954fb71(state)
        _roots.operands[-1].append(value_430)
        state.global_packages_client_ui_primitives_src_icons__c38f3a368c.value = value_430
        value_431 = unit_33c21925dadd.fn_packages_client_ui_primitives_src_icons__8029a48d4c(state)
        _roots.operands[-1].append(value_431)
        state.global_packages_client_ui_primitives_src_icons__c4f3258ea6.value = value_431
        value_432 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__f1a7aecf20(state)
        _roots.operands[-1].append(value_432)
        state.global_packages_client_ui_primitives_src_icons__b17dd09e46.value = value_432
        value_433 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__639e2a313e(state)
        _roots.operands[-1].append(value_433)
        state.global_packages_client_ui_primitives_src_icons__1a79db4438.value = value_433
        value_434 = unit_4b2ea7e94c91.fn_packages_client_ui_primitives_src_icons__3db5176e22(state)
        _roots.operands[-1].append(value_434)
        state.global_packages_client_ui_primitives_src_icons__b55c59a9e8.value = value_434
        value_435 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__ee4b15c8fe(state)
        _roots.operands[-1].append(value_435)
        state.global_packages_client_ui_primitives_src_icons__97722029df.value = value_435
        value_436 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__ece8b73217(state)
        _roots.operands[-1].append(value_436)
        state.global_packages_client_ui_primitives_src_icons__48b7d5192b.value = value_436
        value_437 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__cd5aaa23fa(state)
        _roots.operands[-1].append(value_437)
        state.global_packages_client_ui_primitives_src_icons__ac6cfd89d6.value = value_437
        value_438 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__2fb975368d(state)
        _roots.operands[-1].append(value_438)
        state.global_packages_client_ui_primitives_src_icons__aafb6eed8f.value = value_438
        value_439 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__a8c51821ac(state)
        _roots.operands[-1].append(value_439)
        state.global_packages_client_ui_primitives_src_icons__0d6383442b.value = value_439
        value_440 = unit_51fbe2345311.fn_packages_client_ui_primitives_src_icons__fe76b14cd8(state)
        _roots.operands[-1].append(value_440)
        state.global_packages_client_ui_primitives_src_icons__60794476ff.value = value_440
        value_441 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__1623be04d2(state)
        _roots.operands[-1].append(value_441)
        state.global_packages_client_ui_primitives_src_icons__45215d619a.value = value_441
        value_442 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__c9aaa56141(state)
        _roots.operands[-1].append(value_442)
        state.global_packages_client_ui_primitives_src_icons__7b6d1e5d58.value = value_442
        value_443 = unit_e40dee95250b.fn_packages_client_ui_primitives_src_icons__4aedfa6c26(state)
        _roots.operands[-1].append(value_443)
        state.global_packages_client_ui_primitives_src_icons__32e96fa558.value = value_443
        value_444 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__d7272e0a15(state)
        _roots.operands[-1].append(value_444)
        state.global_packages_client_ui_primitives_src_icons__367215f407.value = value_444
        value_445 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__6028aaab98(state)
        _roots.operands[-1].append(value_445)
        state.global_packages_client_ui_primitives_src_icons__51e3135f3e.value = value_445
        value_446 = unit_51fbe2345311.fn_packages_client_ui_primitives_src_icons__e3ec0c6504(state)
        _roots.operands[-1].append(value_446)
        state.global_packages_client_ui_primitives_src_icons__ed6c0728ee.value = value_446
        value_447 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__2263f36ae5(state)
        _roots.operands[-1].append(value_447)
        state.global_packages_client_ui_primitives_src_icons__21e20b61dc.value = value_447
        value_448 = unit_f9d988191924.fn_packages_client_ui_primitives_src_icons__3c4fc06fac(state)
        _roots.operands[-1].append(value_448)
        state.global_packages_client_ui_primitives_src_icons__0062b088d4.value = value_448
        value_449 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__16a3bec0a6(state)
        _roots.operands[-1].append(value_449)
        state.global_packages_client_ui_primitives_src_icons__0ca84e55eb.value = value_449
        value_450 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__643dcd7ff9(state)
        _roots.operands[-1].append(value_450)
        state.global_packages_client_ui_primitives_src_icons__3264b16417.value = value_450
        value_451 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__8feced5eee(state)
        _roots.operands[-1].append(value_451)
        state.global_packages_client_ui_primitives_src_icons__a4148431fe.value = value_451
        value_452 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__e4161959c2(state)
        _roots.operands[-1].append(value_452)
        state.global_packages_client_ui_primitives_src_icons__d915bfe906.value = value_452
        value_453 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__22c728fcd2(state)
        _roots.operands[-1].append(value_453)
        state.global_packages_client_ui_primitives_src_icons__f60ef7dc8c.value = value_453
        value_454 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__523ea1b66a(state)
        _roots.operands[-1].append(value_454)
        state.global_packages_client_ui_primitives_src_icons__4a007072a2.value = value_454
        value_455 = unit_e40dee95250b.fn_packages_client_ui_primitives_src_icons__1d713cdaa2(state)
        _roots.operands[-1].append(value_455)
        state.global_packages_client_ui_primitives_src_icons__8709c435b6.value = value_455
        value_456 = unit_51fbe2345311.fn_packages_client_ui_primitives_src_icons__93d4b6bcab(state)
        _roots.operands[-1].append(value_456)
        state.global_packages_client_ui_primitives_src_icons__fe84a5cc35.value = value_456
        value_457 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__a46553caf4(state)
        _roots.operands[-1].append(value_457)
        state.global_packages_client_ui_primitives_src_icons__ffee7ef0d4.value = value_457
        value_458 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__78d5ea357f(state)
        _roots.operands[-1].append(value_458)
        state.global_packages_client_ui_primitives_src_icons__e4b77c46fd.value = value_458
        value_459 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__7958832369(state)
        _roots.operands[-1].append(value_459)
        state.global_packages_client_ui_primitives_src_icons__746224ff8d.value = value_459
        value_460 = unit_e40dee95250b.fn_packages_client_ui_primitives_src_icons__292326be23(state)
        _roots.operands[-1].append(value_460)
        state.global_packages_client_ui_primitives_src_icons__8c37d69832.value = value_460
        value_461 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__09d567fd69(state)
        _roots.operands[-1].append(value_461)
        state.global_packages_client_ui_primitives_src_icons__54ed7ebdd0.value = value_461
        value_462 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__f378199154(state)
        _roots.operands[-1].append(value_462)
        state.global_packages_client_ui_primitives_src_icons__56620cdefb.value = value_462
        value_463 = unit_4b2ea7e94c91.fn_packages_client_ui_primitives_src_icons__06ce8c6d86(state)
        _roots.operands[-1].append(value_463)
        state.global_packages_client_ui_primitives_src_icons__727d8e958e.value = value_463
        value_464 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__73980bbf3a(state)
        _roots.operands[-1].append(value_464)
        state.global_packages_client_ui_primitives_src_icons__5f6df813de.value = value_464
        value_465 = unit_d720db95867d.fn_packages_client_ui_primitives_src_icons__ed1c385e58(state)
        _roots.operands[-1].append(value_465)
        state.global_packages_client_ui_primitives_src_icons__487e54c266.value = value_465
        value_466 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__315e5ded0c(state)
        _roots.operands[-1].append(value_466)
        state.global_packages_client_ui_primitives_src_icons__529d57dd8b.value = value_466
        value_467 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__fd20a4cf9d(state)
        _roots.operands[-1].append(value_467)
        state.global_packages_client_ui_primitives_src_icons__e71b66be7e.value = value_467
        value_468 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__a8d6d981be(state)
        _roots.operands[-1].append(value_468)
        state.global_packages_client_ui_primitives_src_icons__8993ddc4d9.value = value_468
        value_469 = unit_d720db95867d.fn_packages_client_ui_primitives_src_icons__9a3c39c83d(state)
        _roots.operands[-1].append(value_469)
        state.global_packages_client_ui_primitives_src_icons__34e329ad8c.value = value_469
        value_470 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__15ab038e32(state)
        _roots.operands[-1].append(value_470)
        state.global_packages_client_ui_primitives_src_icons__d4a998ad62.value = value_470
        value_471 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__f53ddb6466(state)
        _roots.operands[-1].append(value_471)
        state.global_packages_client_ui_primitives_src_icons__8f202da2b8.value = value_471
        value_472 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__72d10789bc(state)
        _roots.operands[-1].append(value_472)
        state.global_packages_client_ui_primitives_src_icons__9dacbe50b5.value = value_472
        value_473 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__dbb126308d(state)
        _roots.operands[-1].append(value_473)
        state.global_packages_client_ui_primitives_src_icons__6615da1c49.value = value_473
        value_474 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__f6edd888b7(state)
        _roots.operands[-1].append(value_474)
        state.global_packages_client_ui_primitives_src_icons__88bb6cddc3.value = value_474
        value_475 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__f531fde595(state)
        _roots.operands[-1].append(value_475)
        state.global_packages_client_ui_primitives_src_icons__59edbf5edc.value = value_475
        value_476 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__0214e4971f(state)
        _roots.operands[-1].append(value_476)
        state.global_packages_client_ui_primitives_src_icons__36816b8e8e.value = value_476
        value_477 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__7670519da1(state)
        _roots.operands[-1].append(value_477)
        state.global_packages_client_ui_primitives_src_icons__6358854ebb.value = value_477
        value_478 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__141ab6f1bc(state)
        _roots.operands[-1].append(value_478)
        state.global_packages_client_ui_primitives_src_icons__d4c30f6274.value = value_478
        value_479 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__efd295b740(state)
        _roots.operands[-1].append(value_479)
        state.global_packages_client_ui_primitives_src_icons__189995f2b0.value = value_479
        value_480 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__b9ddd6660d(state)
        _roots.operands[-1].append(value_480)
        state.global_packages_client_ui_primitives_src_icons__88752017fd.value = value_480
        value_481 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__a5fb0bb179(state)
        _roots.operands[-1].append(value_481)
        state.global_packages_client_ui_primitives_src_icons__762d7a0a95.value = value_481
        value_482 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__e436145792(state)
        _roots.operands[-1].append(value_482)
        state.global_packages_client_ui_primitives_src_icons__a6bfe9074b.value = value_482
        value_483 = unit_d720db95867d.fn_packages_client_ui_primitives_src_icons__d0959ea085(state)
        _roots.operands[-1].append(value_483)
        state.global_packages_client_ui_primitives_src_icons__bb38bcb593.value = value_483
        value_484 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__42c028ad71(state)
        _roots.operands[-1].append(value_484)
        state.global_packages_client_ui_primitives_src_icons__f4e9b2be9f.value = value_484
        value_485 = unit_4b2ea7e94c91.fn_packages_client_ui_primitives_src_icons__f494cf364d(state)
        _roots.operands[-1].append(value_485)
        state.global_packages_client_ui_primitives_src_icons__27fe99ff13.value = value_485
        value_486 = unit_2d850822fe1e.fn_packages_client_ui_primitives_src_icons__e5819012bc(state)
        _roots.operands[-1].append(value_486)
        state.global_packages_client_ui_primitives_src_icons__41ed3c051f.value = value_486
        value_487 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__484a79b4d8(state)
        _roots.operands[-1].append(value_487)
        state.global_packages_client_ui_primitives_src_icons__40eb001825.value = value_487
        value_488 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__f2ef31d751(state)
        _roots.operands[-1].append(value_488)
        state.global_packages_client_ui_primitives_src_icons__f489be4e6e.value = value_488
        value_489 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__31fc83b509(state)
        _roots.operands[-1].append(value_489)
        state.global_packages_client_ui_primitives_src_icons__61959cd608.value = value_489
        value_490 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__07109625bf(state)
        _roots.operands[-1].append(value_490)
        state.global_packages_client_ui_primitives_src_icons__1c47f9c7ac.value = value_490
        value_491 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__57e4116a66(state)
        _roots.operands[-1].append(value_491)
        state.global_packages_client_ui_primitives_src_icons__ee64768df8.value = value_491
        value_492 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__4451f0a4a1(state)
        _roots.operands[-1].append(value_492)
        state.global_packages_client_ui_primitives_src_icons__855dcbb2d9.value = value_492
        value_493 = unit_428c4b5d13d2.fn_packages_client_ui_primitives_src_icons__d060b08a85(state)
        _roots.operands[-1].append(value_493)
        state.global_packages_client_ui_primitives_src_icons__b5cdb0a660.value = value_493
        value_494 = unit_407354bf54fd.fn_packages_client_ui_primitives_src_icons__bb760782f8(state)
        _roots.operands[-1].append(value_494)
        state.global_packages_client_ui_primitives_src_icons__90aa073cfe.value = value_494
        value_495 = unit_160d15c33710.fn_packages_client_ui_primitives_src_icons__bed32b86ee(state)
        _roots.operands[-1].append(value_495)
        state.global_packages_client_ui_primitives_src_icons__88fbf3299d.value = value_495
        value_496 = unit_e40dee95250b.fn_packages_client_ui_primitives_src_icons__4c7e8e78ce(state)
        state.global_packages_client_ui_primitives_src_icons__e9adce7a19.value = value_496
        value_497 = unit_1144eb5582b1.fn_t2p_css_85ec399e35a48b203ed52830bac94b48_e3ad84a1f9(state)
        _roots.operands[-1].append(value_497)
        state.global_t2p_css_85ec399e35a48b203ed52830bac94b48_594bca7ae7.value = value_497
        value_498 = unit_c4137e9840b3.fn_packages_client_ui_primitives_src_Toast__34d2c7d789(state)
        _roots.operands[-1].append(value_498)
        state.global_packages_client_ui_primitives_src_Toast__4989748c6f.value = value_498
        value_499 = unit_c4137e9840b3.fn_packages_client_ui_primitives_src_Toast__96efdb5f8c(state)
        _roots.operands[-1].append(value_499)
        state.global_packages_client_ui_primitives_src_Toast__048a428dc4.value = value_499
        value_500 = unit_c4137e9840b3.fn_packages_client_ui_primitives_src_Toast__ca792bdc9a(state)
        _roots.operands[-1].append(value_500)
        state.global_packages_client_ui_primitives_src_Toast__d0f1e8d6d3.value = value_500
        value_501 = unit_c4137e9840b3.fn_packages_client_ui_primitives_src_Toast__7168438322(state)
        state.global_packages_client_ui_primitives_src_Toast__0763135dba.value = value_501
        value_502 = unit_28ecc144d439.fn_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_347082e873(state)
        _roots.operands[-1].append(value_502)
        state.global_t2p_css_bf8085822d2b2dfcc5255c2cd5279e9f_a2e3b184fa.value = value_502
        value_503 = unit_cfe5237c6d36.fn_packages_client_ui_primitives_src_StateD_fd2286691a(state)
        _roots.operands[-1].append(value_503)
        state.global_packages_client_ui_primitives_src_StateD_b625ae4bf2.value = value_503
        value_504 = unit_cfe5237c6d36.fn_packages_client_ui_primitives_src_StateD_4ee58bc978(state)
        state.global_packages_client_ui_primitives_src_StateD_56569e130d.value = value_504
        value_505 = unit_6722b0d80339.fn_apps_desktop_src_client_WelcomePage_tsx__b298a9335c(state)
        _roots.operands[-1].append(value_505)
        state.global_apps_desktop_src_client_WelcomePage_tsx__d2eb7c08c6.value = value_505
        value_506 = unit_740b8e740103.fn_apps_desktop_src_client_WelcomePage_tsx__9d0f6d2d91(state)
        state.global_apps_desktop_src_client_WelcomePage_tsx__908e355e52.value = value_506
        value_507 = unit_124bf96eefb1.fn_apps_desktop_src_client_welcome_tsx_t2p__9abedf9520(state)
        _roots.operands[-1].append(value_507)
        state.global_apps_desktop_src_client_welcome_tsx_cont_39e0daefd9.value = value_507
        value_508 = unit_124bf96eefb1.fn_apps_desktop_src_client_welcome_tsx_t2p__f02481d259(state)
        _roots.operands[-1].append(value_508)
        state.global_apps_desktop_src_client_welcome_tsx_root_9722dd7344.value = value_508
        value_509 = unit_124bf96eefb1.fn_apps_desktop_src_client_welcome_tsx_t2p__bacfff6be0(state)
        _roots.operands[-1].append(value_509)
        state.global_apps_desktop_src_client_welcome_tsx_t2p__b380e98194.value = value_509
        value_510 = unit_124bf96eefb1.fn_apps_desktop_src_client_welcome_tsx_t2p__6deb105091(state)
        state.global_apps_desktop_src_client_welcome_tsx__ini_8ba20cb2ec.value = value_510
        value_511 = unit_17fdcceac925.fn_t2p_preload_apps_desktop_src_locale_ts_t_5269b17051(state)
        _roots.operands[-1].append(value_511)
        state.global_t2p_preload_apps_desktop_src_locale_ts_e_18d42dd9f8.value = value_511
        value_512 = unit_17fdcceac925.fn_t2p_preload_apps_desktop_src_locale_ts_t_4b601998c1(state)
        _roots.operands[-1].append(value_512)
        state.global_t2p_preload_apps_desktop_src_locale_ts_z_6ff034134c.value = value_512
        value_513 = unit_17fdcceac925.fn_t2p_preload_apps_desktop_src_locale_ts_t_a8d25382ed(state)
        _roots.operands[-1].append(value_513)
        state.global_t2p_preload_apps_desktop_src_locale_ts_j_9f6558e084.value = value_513
        value_514 = unit_17fdcceac925.fn_t2p_preload_apps_desktop_src_locale_ts_t_d658ce7aa7(state)
        _roots.operands[-1].append(value_514)
        state.global_t2p_preload_apps_desktop_src_locale_ts_e_0b78f03add.value = value_514
        value_515 = unit_17fdcceac925.fn_t2p_preload_apps_desktop_src_locale_ts_t_8358d653db(state)
        _roots.operands[-1].append(value_515)
        state.global_t2p_preload_apps_desktop_src_locale_ts_f_4a8660b071.value = value_515
        value_516 = unit_17fdcceac925.fn_t2p_preload_apps_desktop_src_locale_ts_t_7bf8096756(state)
        _roots.operands[-1].append(value_516)
        state.global_t2p_preload_apps_desktop_src_locale_ts_d_3f0f512bd0.value = value_516
        value_517 = unit_17fdcceac925.fn_t2p_preload_apps_desktop_src_locale_ts_t_e9c0f17a23(state)
        _roots.operands[-1].append(value_517)
        state.global_t2p_preload_apps_desktop_src_locale_ts_r_00ba23ae85.value = value_517
        value_518 = unit_17fdcceac925.fn_t2p_preload_apps_desktop_src_locale_ts_t_50f308c794(state)
        _roots.operands[-1].append(value_518)
        state.global_t2p_preload_apps_desktop_src_locale_ts_p_4ab781e201.value = value_518
        value_519 = unit_17fdcceac925.fn_t2p_preload_apps_desktop_src_locale_ts_t_39b905a1f1(state)
        _roots.operands[-1].append(value_519)
        state.global_t2p_preload_apps_desktop_src_locale_ts_d_a80d3ac120.value = value_519
        value_520 = unit_17fdcceac925.fn_t2p_preload_apps_desktop_src_locale_ts_t_5345988726(state)
        _roots.operands[-1].append(value_520)
        state.global_t2p_preload_apps_desktop_src_locale_ts_t_35955e93d9.value = value_520
        value_521 = unit_17fdcceac925.fn_t2p_preload_apps_desktop_src_locale_ts_t_c0de7077ee(state)
        state.global_t2p_preload_apps_desktop_src_locale_ts___3e6d2d4fc6.value = value_521
        value_522 = unit_1fd6d5a33988.fn_t2p_preload_apps_desktop_src_welcome_api_36ce1d702b(state)
        _roots.operands[-1].append(value_522)
        state.global_t2p_preload_apps_desktop_src_welcome_api_bff1097578.value = value_522
        value_523 = unit_1fd6d5a33988.fn_t2p_preload_apps_desktop_src_welcome_api_7665b8e68e(state)
        _roots.operands[-1].append(value_523)
        state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.value = value_523
        value_524 = unit_1fd6d5a33988.fn_t2p_preload_apps_desktop_src_welcome_api_0a496db82d(state)
        state.global_t2p_preload_apps_desktop_src_welcome_api_d70b8dc4d4.value = value_524
        value_525 = unit_4e3c375dbbcb.fn_t2p_preload_apps_desktop_src_preload_wel_7899689816(state)
        _roots.operands[-1].append(value_525)
        state.global_t2p_preload_apps_desktop_src_preload_wel_94c10ba9ca.value = value_525
        value_526 = unit_4e3c375dbbcb.fn_t2p_preload_apps_desktop_src_preload_wel_6c2d2271a0(state)
        _roots.operands[-1].append(value_526)
        state.global_t2p_preload_apps_desktop_src_preload_wel_f55d2be1b7.value = value_526
        value_527 = unit_4e3c375dbbcb.fn_t2p_preload_apps_desktop_src_preload_wel_897ffb5042(state)
        _roots.operands[-1].append(value_527)
        state.global_t2p_preload_apps_desktop_src_preload_wel_2ca8d52a60.value = value_527
        value_528 = unit_4e3c375dbbcb.fn_t2p_preload_apps_desktop_src_preload_wel_c4ff690c85(state)
        _roots.operands[-1].append(value_528)
        state.global_t2p_preload_apps_desktop_src_preload_wel_147f495f03.value = value_528
        value_529 = unit_4e3c375dbbcb.fn_t2p_preload_apps_desktop_src_preload_wel_63329b8576(state)
        state.global_t2p_preload_apps_desktop_src_preload_wel_78f303907e.value = value_529
        value_530 = unit_27b754acc311.fn_t2p_main_apps_desktop_src_welcome_api_ts_566554081e(state)
        _roots.operands[-1].append(value_530)
        state.global_t2p_main_apps_desktop_src_welcome_api_ts_4c5c250e34.value = value_530
        value_531 = unit_27b754acc311.fn_t2p_main_apps_desktop_src_welcome_api_ts_d483dd0aa6(state)
        _roots.operands[-1].append(value_531)
        state.global_t2p_main_apps_desktop_src_welcome_api_ts_1b00a24e80.value = value_531
        value_532 = unit_27b754acc311.fn_t2p_main_apps_desktop_src_welcome_api_ts_edf691d927(state)
        state.global_t2p_main_apps_desktop_src_welcome_api_ts_2228d5b871.value = value_532
        value_533 = unit_bf130831ad61.fn_welcome_main_operations_t2p_u77656c636f6_e1e643dc66(state)
        _roots.operands[-1].append(value_533)
        state.global_welcome_main_operations_pendingWelcomeNo_1452421593.value = value_533
        value_534 = unit_bf130831ad61.fn_welcome_main_operations_t2p_u77656c636f6_b128ea1f4e(state)
        _roots.operands[-1].append(value_534)
        state.global_welcome_main_operations_analyticsEnabled_5c37c2e555.value = value_534
        value_535 = unit_bf130831ad61.fn_welcome_main_operations_t2p_u77656c636f6_2ecc55ef89(state)
        _roots.operands[-1].append(value_535)
        state.global_welcome_main_operations_welcomeBackend_2_b02b9ec457.value = value_535
        value_536 = unit_bf130831ad61.fn_welcome_main_operations_t2p_u77656c636f6_92f690ece8(state)
        _roots.operands[-1].append(value_536)
        state.global_welcome_main_operations_track_23400____0daa460925.value = value_536
        value_537 = unit_bf130831ad61.fn_welcome_main_operations_t2p_init_cell_77_4fa2e07dfc(state)
        state.global_welcome_main_operations__initialization__add01c323c.value = value_537
        value_538 = unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_2d72d4f7b1(state)
        _roots.operands[-1].append(value_538)
        state.global_t2p_main_apps_desktop_src_welcome_window_9b4b2dcc0b.value = value_538
        value_539 = unit_f1a2a2acaf48.fn_t2p_main_apps_desktop_src_welcome_window_ad59454ccc(state)
        _roots.operands[-1].append(value_539)
        state.global_t2p_main_apps_desktop_src_welcome_window_52661efffc.value = value_539
        value_540 = unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_370aa269c4(state)
        state.global_t2p_main_apps_desktop_src_welcome_window_2ceb80a771.value = value_540
        value_541 = unit_98dc5857e65f.fn_t2p_main_apps_desktop_src_locale_ts_t2p__774dd7eb58(state)
        _roots.operands[-1].append(value_541)
        state.global_t2p_main_apps_desktop_src_locale_ts_en_9_a73e686022.value = value_541
        value_542 = unit_98dc5857e65f.fn_t2p_main_apps_desktop_src_locale_ts_t2p__d0cd6579ed(state)
        _roots.operands[-1].append(value_542)
        state.global_t2p_main_apps_desktop_src_locale_ts_zh_1_0b93fc4b14.value = value_542
        value_543 = unit_98dc5857e65f.fn_t2p_main_apps_desktop_src_locale_ts_t2p__e416fdf218(state)
        _roots.operands[-1].append(value_543)
        state.global_t2p_main_apps_desktop_src_locale_ts_ja_2_c877c68bee.value = value_543
        value_544 = unit_98dc5857e65f.fn_t2p_main_apps_desktop_src_locale_ts_t2p__dcd9b3d65b(state)
        _roots.operands[-1].append(value_544)
        state.global_t2p_main_apps_desktop_src_locale_ts_es_3_ad3408a4da.value = value_544
        value_545 = unit_98dc5857e65f.fn_t2p_main_apps_desktop_src_locale_ts_t2p__c28c0a75f3(state)
        _roots.operands[-1].append(value_545)
        state.global_t2p_main_apps_desktop_src_locale_ts_fr_5_3641ca66e8.value = value_545
        value_546 = unit_98dc5857e65f.fn_t2p_main_apps_desktop_src_locale_ts_t2p__7ef97488db(state)
        _roots.operands[-1].append(value_546)
        state.global_t2p_main_apps_desktop_src_locale_ts_de_6_22a0a4f373.value = value_546
        value_547 = unit_98dc5857e65f.fn_t2p_main_apps_desktop_src_locale_ts_t2p__2d1c5f95cc(state)
        _roots.operands[-1].append(value_547)
        state.global_t2p_main_apps_desktop_src_locale_ts_ru_8_9b5db94c3b.value = value_547
        value_548 = unit_98dc5857e65f.fn_t2p_main_apps_desktop_src_locale_ts_t2p__65bdd9257e(state)
        _roots.operands[-1].append(value_548)
        state.global_t2p_main_apps_desktop_src_locale_ts_pt_1_f094e8b5bb.value = value_548
        value_549 = unit_98dc5857e65f.fn_t2p_main_apps_desktop_src_locale_ts_t2p__930903ac87(state)
        _roots.operands[-1].append(value_549)
        state.global_t2p_main_apps_desktop_src_locale_ts_dict_ecf0b3aaa1.value = value_549
        value_550 = unit_98dc5857e65f.fn_t2p_main_apps_desktop_src_locale_ts_t2p__ede268846d(state)
        _roots.operands[-1].append(value_550)
        state.global_t2p_main_apps_desktop_src_locale_ts_t2p__0cb662b282.value = value_550
        value_551 = unit_98dc5857e65f.fn_t2p_main_apps_desktop_src_locale_ts_t2p__738514f179(state)
        state.global_t2p_main_apps_desktop_src_locale_ts__ini_12b3bb049e.value = value_551
        value_552 = unit_11b2ad7b2a50.fn_t2p_main_apps_desktop_src_startup_error__da22c3e0e8(state)
        _roots.operands[-1].append(value_552)
        state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0.value = value_552
        value_553 = unit_11b2ad7b2a50.fn_t2p_main_apps_desktop_src_startup_error__1fdcb2826d(state)
        state.global_t2p_main_apps_desktop_src_startup_error__44133aa1d2.value = value_553
        value_554 = unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_ec26a43185(state)
        _roots.operands[-1].append(value_554)
        state.global_t2p_main_apps_desktop_src_fatal_recovery_acb98c098a.value = value_554
        value_555 = unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_49a7a71db3(state)
        _roots.operands[-1].append(value_555)
        state.global_t2p_main_apps_desktop_src_fatal_recovery_a4e45db605.value = value_555
        value_556 = unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_604f3c1f8e(state)
        _roots.operands[-1].append(value_556)
        state.global_t2p_main_apps_desktop_src_fatal_recovery_42351bd881.value = value_556
        value_557 = unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_75f6635b26(state)
        _roots.operands[-1].append(value_557)
        state.global_t2p_main_apps_desktop_src_fatal_recovery_12fe1926ed.value = value_557
        value_558 = unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_ca6271097b(state)
        _roots.operands[-1].append(value_558)
        state.global_t2p_main_apps_desktop_src_fatal_recovery_8328e50288.value = value_558
        value_559 = unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_c9cb9fca0c(state)
        state.global_t2p_main_apps_desktop_src_fatal_recovery_53b0ed3ec1.value = value_559
        value_560 = unit_13922996df03.fn_t2p_main_apps_desktop_src_microphone_per_582229ec95(state)
        _roots.operands[-1].append(value_560)
        state.global_t2p_main_apps_desktop_src_microphone_per_16bb323728.value = value_560
        value_561 = unit_13922996df03.fn_t2p_main_apps_desktop_src_microphone_per_2543014f49(state)
        state.global_t2p_main_apps_desktop_src_microphone_per_fe3a1b7a55.value = value_561
        value_562 = unit_548e0b0694cf.fn_t2p_main_apps_desktop_src_update_error_t_4a34a61d72(state)
        _roots.operands[-1].append(value_562)
        state.global_t2p_main_apps_desktop_src_update_error_t_e18f0cbcda.value = value_562
        value_563 = unit_548e0b0694cf.fn_t2p_main_apps_desktop_src_update_error_t_9f9c10a272(state)
        _roots.operands[-1].append(value_563)
        state.global_t2p_main_apps_desktop_src_update_error_t_52462a8d7a.value = value_563
        value_564 = unit_548e0b0694cf.fn_t2p_main_apps_desktop_src_update_error_t_59ee22b143(state)
        state.global_t2p_main_apps_desktop_src_update_error_t_f4c842a1d0.value = value_564
        value_565 = unit_e80c1e2c9e1c.fn_t2p_main_apps_desktop_src_update_window__388b30ed1a(state)
        _roots.operands[-1].append(value_565)
        state.global_t2p_main_apps_desktop_src_update_window__9f6dfc94fa.value = value_565
        value_566 = unit_e80c1e2c9e1c.fn_t2p_main_apps_desktop_src_update_window__cdac16bc81(state)
        _roots.operands[-1].append(value_566)
        state.global_t2p_main_apps_desktop_src_update_window__c19ed29ecc.value = value_566
        value_567 = unit_e80c1e2c9e1c.fn_t2p_main_apps_desktop_src_update_window__3157c15ce0(state)
        state.global_t2p_main_apps_desktop_src_update_window__eec207f3df.value = value_567
        value_568 = unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_eeafc2e7c4(state)
        _roots.operands[-1].append(value_568)
        state.global_t2p_main_apps_desktop_src_web_document_t_b6286ececb.value = value_568
        value_569 = unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_50c1f95dc6(state)
        _roots.operands[-1].append(value_569)
        state.global_t2p_main_apps_desktop_src_web_document_t_88947fd7c7.value = value_569
        value_570 = unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_52e4a70215(state)
        _roots.operands[-1].append(value_570)
        state.global_t2p_main_apps_desktop_src_web_document_t_3e057410ec.value = value_570
        value_571 = unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_2a4b525c7e(state)
        _roots.operands[-1].append(value_571)
        state.global_t2p_main_apps_desktop_src_web_document_t_6200ffe844.value = value_571
        value_572 = unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_6c93bdbf67(state)
        _roots.operands[-1].append(value_572)
        state.global_t2p_main_apps_desktop_src_web_document_t_0120dac804.value = value_572
        value_573 = unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_c10da4475d(state)
        state.global_t2p_main_apps_desktop_src_web_document_t_451ba8f806.value = value_573
        value_574 = unit_045cc2b91723.fn_t2p_main_packages_typert_protocol_src_js_d1f8c094cf(state)
        _roots.operands[-1].append(value_574)
        state.global_t2p_main_packages_typert_protocol_src_js_c3dfe6dc18.value = value_574
        value_575 = unit_045cc2b91723.fn_t2p_main_packages_typert_protocol_src_js_d9899e2310(state)
        state.global_t2p_main_packages_typert_protocol_src_js_cbb09dab32.value = value_575
        value_576 = unit_a277b91050d5.fn_browser_replay_driver__startup_t2p_init__2859343d45(state)
        state.global_browser_replay_driver__startup__initiali_d7bb474231.value = value_576

def _initialize(state):
    with state._lock:
        state._require_open()
        if "harness._translated" in state._packages: return
        if "harness._translated" in state._package_errors: raise state._package_errors["harness._translated"]
        initialize_pcc_electron(state)
        initialize_pcc_js(state)
        initialize_pcc_node(state)
        initialize_pcc_npm_clsx(state)
        initialize_pcc_npm_react(state)
        initialize_pcc_npm_react_dom(state)
        initialize_pcc_web(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["harness._translated"] = error
            raise
        state._packages.add("harness._translated")

class Program:
    def __init__(self, context=None, *, entry_mode=None):
        self.context = _Context(False if entry_mode is None else entry_mode) if context is None else context
        if not isinstance(self.context, _Context): raise TypeError('incompatible execution context')
        if entry_mode is not None and self.context._entry_mode != entry_mode: raise ValueError('context entry role differs')
        with self.context._lock:
            _initialize(self.context)

    def close(self):
        self.context.close()

    def __enter__(self):
        self.context._require_open()
        return self

    def __exit__(self, *ignored):
        self.close()

    def call(self, name, *args):
        state = self.context
        with state._lock:
            state._require_open()
            if name == "@entry":
                if len(args) != 0: raise TypeError('direct function argument count')
                try:
                    value = unit_f09360b452b5.fn_browser_replay_driver_t2p_session_main___d20d864f0a(state)
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            raise KeyError(name)

    def run(self):
        return self.call('@entry')
