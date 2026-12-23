package com.vanigaranaya.loanservice.model;

public enum CardType {
    CREDIT("99");

    CardType(String id) {
        this.cardTypeId = id;
    }

    private String cardTypeId;

    public String getCardTypeId() {
        return cardTypeId;
    }
}
