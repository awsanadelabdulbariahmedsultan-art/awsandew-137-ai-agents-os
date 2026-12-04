/**
 * ==============================================================================
 * PROJECT   : AWSAN DEW FOR MARKETING SERVICES - Google Forms Live Connector
 * IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
 * COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
 * ==============================================================================
 */

function onFormSubmit(e) {
  var webhookUrl = "https://n8n-production-7ec3b467.up.railway.app/webhook/awsandew-new-lead";
  var responses = e.namedValues;

  var payload = {
    "source": "Google_Forms_AWSAN_DEW",
    "name": responses["الاسم"] ? responses["الاسم"][0] : (responses["Name"] ? responses["Name"][0] : "New Lead"),
    "phone": responses["رقم الهاتف"] ? responses["رقم الهاتف"][0] : (responses["Phone"] ? responses["Phone"][0] : ""),
    "email": responses["البريد الإلكتروني"] ? responses["البريد الإلكتروني"][0] : (responses["Email"] ? responses["Email"][0] : ""),
    "company": responses["اسم الشركة"] ? responses["اسم الشركة"][0] : "N/A",
    "need": JSON.stringify(responses)
  };

  var options = {
    "method": "post",
    "contentType": "application/json",
    "payload": JSON.stringify(payload)
  };

  UrlFetchApp.fetch(webhookUrl, options);
}
