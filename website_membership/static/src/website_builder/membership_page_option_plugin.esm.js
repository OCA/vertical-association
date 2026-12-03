import {BaseOptionComponent} from "@html_builder/core/base_option_component";
import {registry} from "@web/core/registry";

export class MembershipOption extends BaseOptionComponent {
    static id = "membership_option";
    static template = "website_membership.membershipOption";
}

registry.category("website-options").add(MembershipOption.id, MembershipOption);
