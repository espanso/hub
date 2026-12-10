# Customer Support Replies

Pure-YAML customer support replies for espanso. No scripts or shell commands. Fill-in fields (customer name, order number, carrier and so on) open as a small form, and dates such as "ships by Friday" are filled in automatically.

Replace `[Company]` with your company name after installing, or edit the package file.

## Install

```bash
espanso install customer-support-replies
```

## Triggers

| Trigger | First line |
|---|---|
| `:cs-greet` | Hi form1.customer_name, thank you for contacting [Company]. I am l |
| `:cs-shipped` | Hi form1.customer_name, your order has shipped today. |
| `:cs-delay` | Hi form1.customer_name, I am sorry, your order is taking longer th |
| `:cs-refund` | Your refund has been approved. |
| `:cs-moreinfo` | To look into this, I need a little more information: |
| `:cs-return` | Your return request has been received. |
| `:cs-outofstock` | The item you asked about (form1.item) is out of stock right now. I |
| `:cs-thanks` | Hi form1.customer_name, thank you for taking the time to leave a r |
| `:cs-closed` | Our support desk is closed for today. |

## License

CC0 1.0. These replies come from the free [text expander templates](https://github.com/solhyang98-droid/text-expander-templates) collection, which has more sets by job.
